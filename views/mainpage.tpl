%include("header")
%import settings
<h1>Список компьютеров</h1>
<table border=1>
<tr>
    <th>Hostname</th>
    <th>Дата</th>
    <th>ОС</th>
    <th>Ядро</th>
    <th>Изменений</th>
    <th>C неудалённой<br/>конфигурацией</th>
    <th>Метки</th>
</tr>
%for i in computers:
<tr>
    <td><a href="{{settings.PREFIX}}/computer/{{i.hostname}}">{{i.hostname}}</a></td>
    <td>{{i.date}}</td>
    <td>{{i.os_version}}</td>
    <td>{{i.kernel_version}}</td>
    <td>{{i.count}}</td>
    <td>{{unpurged[i.hostname]}}</td>
    <td>{{', '.join(labels[i.hostname])}}</td>
</tr>
%end 
</table>
%include("footer")
