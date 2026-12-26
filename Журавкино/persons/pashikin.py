# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("kuzma_stepanovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m10/child", "kuzma_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m13/father", "kuzma_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f8/father", "kuzma_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member5", "kuzma_stepanovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m19/relative1", "kuzma_stepanovich_pashikin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f34/father", "kuzma_stepanovich_pashikin"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member2", "kuzma_stepanovich"),
       reject=[Reject(Birth(Date(1804, 7, 23)))])

# ai: Дочь Козьмы Степановича Пашикина; в ревизии 1850 года записана в его семье (двор 78).
person("vasilisa_kuzminichna",
       mention("r1:Журавкино/57-1-405/1839/birth/f34/child", "vassa_kuzminichna_pashikina"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member9", "vasilisa_kuzminichna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("akilina_fedotovna",
       mention("r1:Журавкино/57-1-391/1810/birth/f11/child", "akilina_fedotovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member6", "akilina"),
       mention("r1:Журавкино/57-1-404/1835/birth/m23/godmother", "akilina_fedotovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f34/mother", "akilina_fedotovna_pashikina"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member7", "akilina_fedotovna"))
