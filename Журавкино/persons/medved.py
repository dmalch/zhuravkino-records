# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("ivan_mihajlovich",
       mention("r1:Журавкино/57-6-105/1822/birth/f18/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m40/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m31/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/45/member1", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m20/father", "ivan_mihajlovich_medved"),
       mention("r1:Журавкино/12-1-1767/1850/household/51/member1", "ivan_mihajlovich"))

person("evdokija_vasilevna",
       mention("r1:Журавкино/57-6-148/1832/birth/m31/mother", "evdokija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/45/member2", "evdokija"),
       mention("r1:Журавкино/57-6-181/1838/birth/m20/mother", "evdokija_vasilevna_medved"),
       mention("r1:Журавкино/12-1-1767/1850/household/51/member4", "evdokija_vasilevna"))
