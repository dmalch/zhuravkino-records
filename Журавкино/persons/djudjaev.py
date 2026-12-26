# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("varvara_alekseevna_djudjaeva",
       mention("r1:Журавкино/57-7-81/1905/birth/f26/godmother", "varvara_alekseevna_djudjaeva"),
       mention("r1:Журавкино/57-7-81/1906/birth/f65/godmother", "varvara_alekseevna_djudjaeva"))

person("egor_perfilovich_djudjaev",
       mention("r1:Журавкино/57-1-406/1840/birth/m6/child", "egor_perfilovich_djudjaev"),
       mention("r1:Журавкино/57-1-406/1840/death/m9/deceased", "egor_perfilovich_djudjaev"))

# ai: Муж Евфросинии Назаровны: они рядом в списке избирателей 1917 года (№ 267 и 268) и родители
# ai: ребёнка 1914 года (мужская № 74).
person("fedor_sisoevich_djudjaev",
       mention("r1:Журавкино/57-8-87/1914/birth/m74/father", "fedor_sisoevich_djudjaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/267/person", "fedor_sisojovich_djudjaev"),
       name=Name(aliases=["Сисойович"]))

person("efrosinija_nazarovna_djudjaeva",
       mention("r1:Журавкино/57-8-87/1914/birth/m74/mother", "efrosinija_nazarovna_djudjaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/268/person", "efrosinija_nazarovna_djudjaeva"))

person("pelageja_kuzminichna_semakova",
       mention("r1:Журавкино/57-4-1244/1915/marriage/5/bride", "pelageja_kuzminichna_djudjaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/697/person", "pelageja_kuzminichna_semakova"))
