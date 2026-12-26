# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("georgij_alekseevich_kargin",
       mention("r1:Журавкино/57-7-81/1905/birth/f26/father", "georgij_alekseevich_kargin"),
       mention("r1:Журавкино/57-7-81/1906/birth/f65/father", "georgij_alekseevich_kargin"))

person("vassa_martinovna_kargina",
       mention("r1:Журавкино/57-7-81/1905/birth/f26/mother", "vassa_martinovna_kargina"),
       mention("r1:Журавкино/57-7-81/1906/birth/f65/mother", "vassa_martinovna_kargina"))
