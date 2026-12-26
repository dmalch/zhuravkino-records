# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Шумбасов, отец Назара, жениха 1841 года (№ 7).
person("timofej_mihajlovich",
       mention("r1:Журавкино/12-1-229/1795/household/19/member6", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-45/1803/marriage/6/groom", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m7/father", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m2/godfather", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m23/father", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m6/father", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m2/relative1", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m22/father", "timofej_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member2", "timofej_mihajlovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/7/relative1", "timofej_mihajlovich_shunbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member1", "timofej_mihajlovich"))
