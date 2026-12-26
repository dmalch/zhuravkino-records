# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("mihail_ivanovich_ushakov",
       mention("r1:Журавкино/57-1-405/1839/marriage/6/groom", "mihail_ivanovich_ushakov"),
       mention("r1:Журавкино/57-1-406/1840/birth/m18/father", "mihail_ivanovich_ushakov"))

person("anastasija_grigorevna",
       mention("r1:Журавкино/12-1-1378/1834/household/15/member5", "anastasija_grigorevna"),
       mention("r1:Журавкино/57-1-405/1839/marriage/6/bride", "anastasija_grigorevna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m18/mother", "anastasija_grigorevna_ushakova"))
