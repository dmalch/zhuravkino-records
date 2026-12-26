# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Дворовая Слепцовых; в 1842 году (мужская № 6) названа с фамилией, «Ульяна Тимофеева Хахлова».
person("juliana_timofeevna",
       mention("r1:Журавкино/57-6-102/1821/marriage/6/bride", "juliana_timofeevna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f49/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f8/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f32/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m22/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1ж/member2", "juliana_timofeevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f2/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m6/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f9/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f40/godmother", "juliana_timofeevna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m6/godmother", "juliana_timofeevna_hahlova"))

person("aleksandr_mihajlovich_hahlov",
       mention("r1:Журавкино/57-1-406/1840/birth/m5/godfather", "aleksandr_mihajlovich_hahlov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/14/witness4", "aleksandr_mihajlovich_hahlov"))
