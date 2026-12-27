#!/usr/bin/python3
# coding=utf-8

"""Software configuration monitoring application"""

import datetime
import socket
import bottle
import jsondiff

# from bottle import view, request, response, static_file, abort, redirect
from sqlalchemy import func
from bottle import view, request, abort, static_file, template
import settings
from my_db import Session, ComputerSoftware

bottle.BaseRequest.MEMFILE_MAX = 1024 * 1024 * 4
app = application = bottle.Bottle()


def labelmatch(hardware):
    return []
    labels = []
#    session = Session()
#    t = session.query(GroupMatch).all()
#    session.close()
#    for i in t:
#        if hardwarematches(hardware, i.match):
#            labels.append(i.groupname)
#    return list(set(labels))


@app.error(404)
def error404(error_m):
    """Error 404 page"""
    return template(
        "404_template",
        refresh=5,
        url=settings.PREFIX,
        title="Страница не найдена",
        body=error_m.body,
    )


@app.route(settings.PREFIX + "/")
@view("mainpage")
def main():
    """Main view page"""
    session = Session()
    computers = session.query(
        ComputerSoftware.hostname,
        func.max(ComputerSoftware.date).label("date"),
        func.count(ComputerSoftware.hostname).label("count"),
        ComputerSoftware.packagelist,
        ComputerSoftware.os_version,
        ComputerSoftware.kernel_version
    ).order_by(ComputerSoftware.date.desc())
    computers = computers.group_by(ComputerSoftware.hostname).order_by(
        ComputerSoftware.date.desc()
    )
    computers = computers.all()
    session.close()
    labels = {}
    unpurged = {}
    for i in computers:
        labels[i.hostname] = labelmatch(i.packagelist)
        unpurged[i.hostname] = len(i.packagelist['unpurged'])
    return dict(computers=computers, labels=labels, unpurged=unpurged)


@app.route(settings.PREFIX + r"/img/<filename:re:.*\.svg>")
def send_files(filename):
    """Static file server"""
    return static_file(filename, root="./img/", mimetype="image/svg+xml")


@app.route(settings.PREFIX + "/computer/<name>")
@app.route(settings.PREFIX + "/computer/<name>/<version1:int:[0-9]+>")
@view("computer")
def computerview(name, version1=None):
    """View computer hardware"""
    session = Session()
    computers = (
        session.query(ComputerSoftware)
        .order_by(ComputerSoftware.date.desc())
        .filter(ComputerSoftware.hostname == name)
    )
    if version1 is not None:
        # specific version
        computers = computers[version1 : version1 + 1]
    else:
        computers = computers.all()
        version1 = 0
    session.close()
    hostname = ""
    if computers:
        hostname = computers[0].hostname
    else:
        abort(404, f"Компьютер {name} не найден")
    return dict(computers=computers, hostname=hostname, start=version1)


@app.route(
    settings.PREFIX + "/computer/<name>/<version1:int:[0-9]+>/<version2:int:[0-9]+>"
)
@view("diffview")
def diffview(name, version1, version2):
    """View computer hardware"""
    session = Session()
    computers = (
        session.query(ComputerSoftware)
        .order_by(ComputerSoftware.date.desc())
        .filter(ComputerSoftware.hostname == name)
    )
    # this is diff
    length = computers.count()
    try:
        computer1 = computers[version1]
        computer2 = computers[version2]
    except IndexError:
        abort(404, f"Версии аппаратуры {version1}-{version2} не найдены для {name}")
    session.close()
    hostname = ""
    if computer1 and computer2:
        hostname = computer2.hostname
    else:
        abort(404, f"Компьютер {name} не найден")
    diff = jsondiff.diff(
        computer1.packagelist, computer2.packagelist, syntax="explicit", marshal=True
    )
    return dict(
        computer1=computer1,
        computer2=computer2,
        hostname=hostname,
        start=version1,
        end=version2,
        length=length,
        diff=diff,
    )


@app.route(settings.PREFIX + "/data", method="POST")
def post_data():
    """Data receiver endpoing"""
    ip_addr = request.environ.get("REMOTE_ADDR")
    hostname = request.environ.get("REMOTE_HOST")
    if hostname is None:
        hostname = socket.gethostbyaddr(ip_addr)[0]
    if hostname == "":
        hostname = ip_addr
    data = request.json
    for i in ['os', 'unpurged', 'versions']:
        if not i in data.keys():
            return abort(412, f'Precondition failed, {i} not found')
    session = Session()
    computer = (
        session.query(ComputerSoftware)
        .filter(ComputerSoftware.hostname == hostname)
        .order_by(ComputerSoftware.date.desc())
        .limit(1)
        .all()
    )
    if computer:
        # Data is present - compare, then add new
        os_version=data['os']['os'] + ':' + data['os']['version']
        kernel_version=data['os']['kernel']
        if jsondiff.diff(computer[0].packagelist, data, syntax="explicit") or (computer[0].os_version != os_version) or (computer[0].kernel_version != kernel_version):
            cdata = ComputerSoftware(
                hostname=hostname,
                ip=ip_addr,
                date=datetime.datetime.now(),
                packagelist=data,
                os_version=os_version,
                kernel_version=kernel_version,
            )
            session.add(cdata)
    else:
        # Data not present - insert
        os_version=data['os']['os'] + ':' + data['os']['version']
        kernel_version=data['os']['kernel']
        cdata = ComputerSoftware(
            hostname=hostname, 
            ip=ip_addr,
            date=datetime.datetime.now(),
            packagelist=data,
            os_version=os_version,
            kernel_version=kernel_version,
        )
        session.add(cdata)
    session.commit()
    session.close()
    return dict()


if __name__ == "__main__":
    bottle.run(app=app, debug=True, reloader=True, host="127.0.0.1", port=8888)
