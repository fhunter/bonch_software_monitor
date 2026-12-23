%include("header")
%import settings
%from utils import json2tree
<h1>Пакеты компьютера {{hostname}}</h1>
<a href="{{settings.PREFIX}}/">Обратно к списку</a>
<table border=1 width=100%>
<tr>
    <th width=10%>Дата<br/>IP</th>
    <th>Пакеты</th>
    <th>Не убранные</th>
</tr>
%j=0
%for i in computers:
<tr>
<td valign=top>
    <a id="link_{{j}}"></a>
    <a href="{{settings.PREFIX}}/computer/{{hostname}}/{{j + start}}">{{i.date}}</a>
    <br/>{{i.ip}}<br/>
%if j > 0:
    <a href="#link_{{j-1}}"><button>&uarr;</button></a>
%end
%if len(computers) > 1:
&nbsp;{{j + start}}&nbsp;
%end
%if j < len(computers)-1:
    <a href="#link_{{j+1}}"><button>&darr;</button></a>
%end
<br/>
%if (len(computers) > 0) and (j < len(computers)-1):
<a href="{{settings.PREFIX}}/computer/{{hostname}}/{{j + start}}/{{j + start + 1}}">
    <button>Сравнить</button>
</a>
%end
</td>
<td valign=top> <!-- Пакеты -->
<table border=1><tr><th>Пакет</th><th>Версия</th></tr>
%for pkg in i.packagelist['versions'].keys():
<tr><td>{{ pkg }}</td><td>{{i.packagelist['versions'][pkg]}}</td></tr>
%end
</table>
</td> <!-- Пакеты -->
<td valign=top> <!-- Не убранные -->
<ul>
%if 'deinstall' in i.packagelist['status']:
%for k in i.packagelist['status']['deinstall']:
<li>{{k}}</li>
%end
%end
</ul>
</td> <!-- Не убранные -->
</tr>
%j=j+1
%end
</table>
%include("footer")
