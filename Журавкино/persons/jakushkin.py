# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Фамилия мужа — Якункин, он же Якушкин; в 1841 году (женская № 19), восприемницей, она
# ai: «Прошкина».
person("varvara_lavrovna",
       mention("r1:Журавкино/57-6-148/1832/birth/m1/godmother", "varvara_lavrovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m30/mother", "varvara_lavrovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m34/godmother", "varvara_lavrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m5/mother", "varvara_lavrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m19/mother", "varvara_lavrovna_jakushkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f19/godmother", "varvara_lavrovna_proshkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f23/mother", "varvara_lavrovna"),
       name=Name(surname="Якушкина", aliases=["Прошкина"]))

person("ivan_timofeevich_jakushkin",
       mention("r1:Журавкино/57-7-81/1906/marriage/33/groom", "ivan_timofeevich_jakushkin"),
       mention("r1:Журавкино/57-7-81/1906/marriage/38/witness4", "ivan_timofeevich_jakushkin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f87/father", "ivan_timofeevich_jakushkin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m18/father", "ivan_timofeevich_jakushkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1243/person", "ivan_timofeevich_jakushkin"))

person("nikolaj_timofeevich_jakushkin",
       mention("r1:Журавкино/57-7-81/1906/marriage/33/witness3", "nikolaj_timofeevich_jakushkin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m62/father", "nikolaj_timofeevich_jakushkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m22/godfather", "nikolaj_timofeevich_jakushkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1241/person", "nikolaj_timofeevich_jakushkin"))

person("ksenija_onisimovna_jakushkina",
       mention("r1:Журавкино/57-7-81/1906/marriage/33/bride", "ksenija_onisimovna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1907/birth/f87/mother", "ksenija_onisimovna_jakushkina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m18/mother", "ksenija_onisimovna_jakushkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1244/person", "ksenija_onisimovna_jakushkina"))

person("andrej_vasilevich_jakushkin",
       mention("r1:Журавкино/57-7-81/1907/birth/m120/father", "andrej_vasilevich_jakushkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m134/father", "andrej_vasilevich_jakushkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1264/person", "andrej_vasilevich_jakushkin"))

person("tatjana_vasilevna_jakushkina",
       mention("r1:Журавкино/57-7-81/1907/birth/m120/mother", "tatjana_vasilevna_jakushkina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m134/mother", "tatjana_vasilevna_jakushkina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m88/godmother", "tatjana_vasilevna_jakushkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1265/person", "tatjana_vasilevna_jakushkina"))

person("ksenija_nikiforovna_jakushkina",
       mention("r1:Журавкино/57-7-81/1907/birth/m62/mother", "ksenija_nikiforovna_jakushkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1242/person", "ksenija_nikiforovna_jakushkina"))
