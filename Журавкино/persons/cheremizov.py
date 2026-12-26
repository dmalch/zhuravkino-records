# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родился около 1797 года: в ревизии 1834 года ему 37 лет, венчан в 1812-м. Дата 17.02.1804 в
# ai: ревизии 1850 года — день рождения другого Ивана Антоновича.
person("ivan_antonovich_3",
       mention("r1:Журавкино/57-6-79а/1812/marriage/6/groom", "ivan_antonovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f1/father", "ivan_antonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/69/member1", "ivan_antonovich"),
       mention("r1:Журавкино/57-6-225/1841/death/f6/relative1", "ivan_antonovich_cheremizov"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/relative2", "ivan_antonovich_cheremizov"),
       mention("r1:Журавкино/12-1-1767/1850/household/79/member1", "ivan_antonovich"))

# ai: Дочь Ивана Антоновича Черемизова: 3 года в ревизии 1834 года, умерла 18.06.1841, 10 лет.
person("neonilla_ivanovna_cheremizova",
       mention("r1:Журавкино/12-1-1385/1834/household/69/member5", "neonilla_ivanovna"),
       mention("r1:Журавкино/57-6-225/1841/death/f6/deceased", "neonilla_ivanovna"))
