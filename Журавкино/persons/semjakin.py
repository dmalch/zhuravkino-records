# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("filipp_ivanovich_semjakin",
       mention("r1:Журавкино/57-6-181/1838/birth/m37/child", "filipp_ivanovich_semjakin"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member5", "filipp_ivanovich"))

# ai: Семякин, родился в 1822 году; венчан 9.02.1842 (№ 9) с Евдокией Ивановной Чижаевой, в ревизии
# ai: 1850 года (двор 18) записан с ней, племянник главы двора.
person("pavel_nikitich",
       mention("r1:Журавкино/57-6-105/1822/birth/m2/child", "pavel_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member14", "pavel_nikitich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/9/groom", "pavel_nikitich_semjakin"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member8", "pavel_nikitich"))
