# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("andrej_ivanovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member6", "andrej_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/4/groom", "andrej_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m25/father", "andrej_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m34/father", "andrej_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/1/witness2", "andrej_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/7/witness2", "andrej_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f18/father", "andrej_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member1", "andrej_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f24/father", "andrej_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f41/father", "andrej_ivanovich_ahremov"))

person("marija_titovna",
       mention("r1:Журавкино/57-6-100/1820/marriage/4/bride", "marija_titovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f18/mother", "marija_titovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member7", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f24/mother", "marija_titovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f41/mother", "marija_titovna_ahremova"))
