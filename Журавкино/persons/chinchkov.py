# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Крестила у Дмитрия Антоновича Рычкова в 1839 (мужская № 26) и 1842 (мужская № 18) годах вместе
# ai: с Петром Иосифовичем Кичаевым. Фамилия написана «Чиньчкова» и «Чипчикина».
person("akilina_prohorovna_chinchkova",
       mention("r1:Журавкино/57-1-405/1839/birth/m26/godmother", "akilina_prohorovna_chinchkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/godmother", "akilina_prohorovna_chipchikina"),
       name=Name(aliases=["Чипчикина"]))
