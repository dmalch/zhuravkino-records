# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("praskovja_timofeevna",
       mention("r1:Журавкино/12-1-688/1816/household/11/member2", "praskovja"),
       mention("r1:Журавкино/57-6-90/1816/marriage/2/bride", "praskovja_timofeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f14/mother", "praskovja_timofeevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1е/member2", "praskovja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m26/mother", "praskovja_timofeevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f21/mother", "praskovja_timofeevna_krivaja"))
