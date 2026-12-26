# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Reject, mention, person

# ai: Родился 20.02.1842 по метрической книге; ревизия 1850 года (двор 20) ставит 23.02.
person("fedot_semenovich_garshkov",
       mention("r1:Журавкино/57-1-409/1842/birth/m10/child", "fedot_semenovich_garshkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member6", "fedot_semenovich"),
       reject=[Reject(Birth(Date(1842, 2, 23)))])
