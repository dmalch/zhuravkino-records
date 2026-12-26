# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Сын Авксентия Макаровича и Марфы Васильевны, родился 1.03.1841 (мужская № 10); та же дата
# ai: стоит в ревизии 1850 года (двор 66).
person("konon_avksentievich",
       mention("r1:Журавкино/57-6-225/1841/birth/m10/child", "konon_avksentievich_moturin"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member5", "konon_avksentievich"))
