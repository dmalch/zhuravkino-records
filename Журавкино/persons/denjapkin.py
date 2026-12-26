# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Known, mention, person

person("ivan_dmitrievich_denjapkin",
       mention("r1:Журавкино/57-7-81/1903/birth/m48/father", "ivan_dmitrievich_denjapkin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m52/father", "ivan_dmitrievich_denjapkin"),
       mention("r1:Журавкино/card/wwi/chelovek_gospital1097655/person", "ivan_dmitrievich_denjapkin"))

# ai: Родился 3.02.1849, записан в ревизии 1850 года (двор 29); избиратель 1917 года (№ 276), 68
# ai: лет.
person("dmitrij_petrovich_denjapkin",
       mention("r1:Журавкино/12-1-1767/1850/household/29/member3", "dmitrij_petrovich"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/276/person", "dmitrij_petrovich_denjapkin"))

person("ivan_dmitrievich_denjapkin_2",
       mention("r1:Журавкино/1068-1-1208/1917/listed/298/person", "ivan_dmitrievich_denjapkin"),
       known=[Known(Birth(Date(1889)))])

# ai: Избиратель 1917 года (№ 278), поручитель на свадьбе 1915 года (№ 9).
person("moisej_dmitrievich_denjapkin",
       mention("r1:Журавкино/57-4-1244/1915/marriage/9/witness1", "moisej_dmitrievich_denjapkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/278/person", "moisej_dmitrievich_denjapkin"))

person("marija_leontievna_denjapkina",
       mention("r1:Журавкино/57-7-81/1903/birth/m48/mother", "marija_leontievna_denjapkina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m52/mother", "marija_leontievna_denjapkina"))

person("flor_ivanovich_denjapkin",
       mention("r1:Журавкино/57-4-1244/1915/marriage/9/groom", "flor_ivanovich_denjapkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/295/person", "flor_ivanovich_denjapkin"))
