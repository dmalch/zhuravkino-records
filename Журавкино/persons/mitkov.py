# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Венчан в 1842 году (№ 1), 19 лет, с Екатериной Михайловной. В ревизии 1850 года (двор 101) он
# ai: «Лаврентиевич»: отца зовут то Иларион, то Лаврентий.
person("petr_ilarionovich_mitkov",
       mention("r1:Журавкино/57-1-409/1842/marriage/1/groom", "petr_ilarionovich_mitkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/101/member2", "petr_lavrentievich"),
       name=Name(aliases=["Лаврентиевич"]))
