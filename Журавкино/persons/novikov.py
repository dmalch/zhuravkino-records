# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Венчан в 1832 году, отец в 1836-м и 1840-м (мужская № 14); жена Анна Максимовна.
person("evdokim_sergeevich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member6", "evdokim_sergeevich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/8/groom", "evdokim_sergeevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member7", "evdokim_sergeevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f27/father", "evdokim_sergeevich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m14/father", "evdokim_sergeevich_novikov"))

person("filipp_isaievich_novikov",
       mention("r1:Журавкино/57-6-225/1841/marriage/11/witness4", "filipp_isaievich_novikov"),
       mention("r1:Журавкино/57-6-225/1841/marriage/14/witness3", "filipp_isaievich_novikov"))
