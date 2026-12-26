# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ksenija_ionovna_rychkova",
       mention("r1:Журавкино/57-1-405/1839/birth/f28/godmother", "ksenija_ionovna_rychkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f37/godmother", "ksenija_ionovna_rychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f27/godmother", "ksenija_ionovna_rychkova"))

# ai: Жена Дмитрия Антоновича Рычкова. Отчество «Александровна» стоит только в записи 1836 года
# ai: (мужская № 20); в 1839 (мужская № 26), 1841 (женская № 33) и 1842 годах (мужская № 18) она
# ai: «Андреевна».
person("irina_aleksandrovna_rychkova",
       mention("r1:Журавкино/57-6-168/1836/birth/m20/mother", "irina_aleksandrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m26/mother", "irina_andreevna_rychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f33/godmother", "irina_andreevna_rychkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/mother", "irina_andreevna"),
       name=Name(aliases=["Андреевна"]))

person("dmitrij_antonovich_rychkov",
       mention("r1:Журавкино/57-1-405/1839/birth/m26/father", "dmitrij_antonovich_rychkov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/father", "dmitrij_antonovich"))
