""" Module for html formatting json hardware data """

from bottle import template
from copy import deepcopy

def debug_diff(diff):
    outdata = ""
    if diff:
        tmp_diff = deepcopy(diff)
        for i in ["update","insert","delete"]:
            if "$" + i in tmp_diff:
#                if list(tmp_diff["$" + i].keys()) != ["children"]:
#                    outdata += "<b>" + i.capitalize() + ":</b> " + str(tmp_diff["$" + i]) + "<br/>"
                 outdata += "<b>" + i.capitalize() + ":</b> " + str(tmp_diff["$" + i]) + "<br/>"
    return outdata

def json2tree(data, depth= 1, diff= None, lr= None, added=False, deleted=False):
    """ Forms html representation of software json data. Recursively
        $insert -> right, green
        $delete -> left, red
        $update -> ????
    """
    outdata = "<div>"
    outdata +="<table>"
    outdata +="<tr><th>Пакет</th><th>Версия</th></tr>"
    for i in data['versions'].keys():
        outdata += f"<tr><td>{i}</td><td>{data['versions'][i]}</td></tr>"
    outdata += "</table>\n"
    outdata +="<table>"
    outdata +="<tr><th>Не удалённый</th></tr>"
    for i in data['unpurged']:
        outdata += f"<tr><td>{i}</td></tr>"
    outdata +="</table>\n"

    # FIXME: this is debug (begin)
    #outdata += debug_diff(diff)
    # FIXME: this is debug (end)

    outdata += """\n</div>"""
    return outdata
