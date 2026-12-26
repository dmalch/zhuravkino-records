# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Дочь Карпа и его второй жены Василисы Михайловны, венчанных в 1839 году: родилась 14.09.1841,
# ai: в ревизии 1850-го (двор 98) ей «8 лет».
person("anna_karpovna_ostapova",
       mention("r1:Журавкино/57-6-225/1841/birth/f30/child", "anna_karpovna_astapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member15", "anna_karpovna"))

person("vera_andreevna_astapova",
       mention("r1:Журавкино/57-1-409/1842/birth/f28/child", "vera_andreevna_astapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member12", "vera_andreevna"))
