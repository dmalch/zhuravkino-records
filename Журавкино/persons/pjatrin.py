# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

# ai: Трижды крестила у одних и тех же Сандиных: 1850, 1853 и 1855 годы. Фамилия в записи 1853 года
# ai: прочитана неуверенно.
person("stepanida_grigorevna_pjatrina",
       mention("r1:Журавкино/57-1-425а/1850/birth/f30/godmother", "stepanida_grigorevna_pjatrina"),
       mention("r1:Журавкино/57-6-367/1853/birth/m11/godmother", "stepanida_grigorevna_ljakiotkina"),
       mention("r1:Журавкино/57-1-431/1855/birth/f19/godmother", "stepanida_grigorevna_pjatrina"),
       reject=[Reject(Name(surname="Лякиоткина?"))])

person("matrona_iakimovna_sandina",
       mention("r1:Журавкино/57-4-1244/1915/marriage/2/bride", "matrona_iakimovna_pjatrina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/685/person", "matrona_iakimovna_sandina"))
