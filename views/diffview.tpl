%include("header")
%import settings
%from utils import json2tree
<h1>Сравнение программного обеспечения компьютера {{hostname}}</h1>
<a href="{{settings.PREFIX}}/computer/{{hostname}}">Обратно к {{hostname}}</a>
<div class="row">
<div class="column">
<h2>Версия {{start}}<br/>{{computer1.date}}</h2>

%if start > 0:
    <a href="{{settings.PREFIX}}/computer/{{hostname}}/{{start-1}}/{{end}}"><button>&larr;</button></a>
%end
&nbsp;{{start}}&nbsp;
%if start < length-1:
    <a href="{{settings.PREFIX}}/computer/{{hostname}}/{{start+1}}/{{end}}"><button>&rarr;</button></a>
%end

{{! json2tree(computer1.packagelist, diff=diff, lr='l' )}}
</div>
<div class="column">
<h2>Версия {{end}}<br/>{{computer2.date}}</h2>

%if end > 0:
    <a href="{{settings.PREFIX}}/computer/{{hostname}}/{{start}}/{{end-1}}"><button>&larr;</button></a>
%end
&nbsp;{{end}}&nbsp;
%if end < length-1:
    <a href="{{settings.PREFIX}}/computer/{{hostname}}/{{start}}/{{end+1}}"><button>&rarr;</button></a>
%end

{{! json2tree(computer2.packagelist, diff=diff, lr='r' )}}
</div>
</div>

%include("footer")
