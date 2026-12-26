# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("onisim_gavriilovich_kotaev",
       mention("r1:Журавкино/57-7-81/1903/birth/f54/godfather", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1904/marriage/12/witness1", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/marriage/16/witness1", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/birth/f37/father", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/birth/f99/godfather", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1906/birth/f94/godfather", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-8-87/1909/birth/m55/godfather", "onisim_gavriilovich_kotaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/421/person", "onisim_gavriilovich_kataev"),
       name=Name(aliases=["Катаев"]))

# ai: Родился в 1907 году (мужская № 56). Красноармеец, пропал без вести в декабре 1944 года; в
# ai: донесении о потерях фамилия написана «Катаев».
person("mihail_ivanovich_kotaev",
       mention("r1:Журавкино/57-7-81/1907/birth/m56/child", "mihail_ivanovich_kotaev"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie60157333/person", "mihail_ivanovich_kataev"),
       name=Name(aliases=["Катаев"]))

person("aleksej_gavriilovich_kotaev",
       mention("r1:Журавкино/57-7-81/1903/death/f68/relative1", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1904/marriage/12/witness3", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1904/birth/m81/godfather", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/marriage/16/witness3", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/birth/f25/father", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/death/f12/relative1", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m42/godfather", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-8-87/1909/marriage/12/witness4", "aleksej_kotaev"),
       mention("r1:Журавкино/57-8-87/1909/birth/m10/godfather", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f64/godfather", "aleksej_gavriilovich_kotaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/367/person", "aleksej_gavriilovich_kataev"),
       name=Name(aliases=["Катаев"]))

person("irina_alekseevna_kotaeva",
       mention("r1:Журавкино/57-7-81/1905/birth/f25/child", "irina_alekseevna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1905/death/f12/deceased", "irina_alekseevna_kotaeva"))

person("akilina_markovna_kotaeva",
       mention("r1:Журавкино/57-7-81/1905/marriage/16/bride", "akilina_markovna_barmina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m35/mother", "akilina_markovna_kotaeva"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f80/mother", "akilina_markovna_kotaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/414/person", "akilina_kataeva"),
       name=Name(aliases=["Катаева"]))

# ai: В записях 1903 и 1907 годов «Евдокимовна». В 1905 году писец дал ей отчество по имени мужа,
# ai: «Феодорова».
person("aleksandra_evdokimovna_kotaeva",
       mention("r1:Журавкино/57-7-81/1903/birth/f50/mother", "aleksandra_evdokimovna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1905/birth/m78/mother", "aleksandra_fedorovna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1907/birth/m82/mother", "aleksandra_evdokimovna_kotaeva"),
       reject=[Reject(Name(patronymic="Федоровна"))])

person("dmitrij_fedorovich_kotaev",
       mention("r1:Журавкино/57-7-81/1905/birth/m78/child", "dmitrij_fedorovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1906/death/m14/deceased", "dmitrij_fedorovich_kotaev"))

person("fedor_ignatievich_kotaev",
       mention("r1:Журавкино/57-7-81/1903/birth/f50/father", "fedor_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1904/death/f43/relative1", "fedor_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/birth/m78/father", "fedor_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1906/death/m14/relative1", "fedor_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m82/father", "fedor_ignatievich_kotaev"))

person("georgij_ignatievich_kotaev",
       mention("r1:Журавкино/57-7-81/1905/marriage/16/groom", "georgij_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m35/father", "georgij_ignatievich_kotaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/f96/godfather", "georgij_ignatievich_kotaev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f80/father", "georgij_ignatievich_kotaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/413/person", "egor_ignatievich_kataev"),
       name=Name(aliases=["Катаев"]))

person("grigorij_onisimovich_kotaev",
       mention("r1:Журавкино/57-7-81/1907/birth/f87/godfather", "grigorij_onisimovich_kotaev"),
       mention("r1:Журавкино/57-8-87/1909/birth/f25/godfather", "grigorij_onisimovich_kotaev"),
       mention("r1:Журавкино/57-8-87/1911/birth/m40/godfather", "grigorij_onisimovich_kotaev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f4/father", "grigorij_onisimovich_kotaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/423/person", "grigorij_onisimovich_kataev"),
       name=Name(aliases=["Катаев"]))

person("anastasija_ivanovna_kotaeva",
       mention("r1:Журавкино/57-8-87/1909/birth/f25/godmother", "anastasija_ivanovna_kotaeva"),
       mention("r1:Журавкино/57-8-87/1911/birth/m40/godmother", "anastasija_ivanovna_kotaeva"))

person("ekaterina_ignatievna_kotaeva",
       mention("r1:Журавкино/57-7-81/1905/birth/m78/godmother", "ekaterina_ignatievna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1907/birth/m35/godmother", "ekaterina_ignatievna_kotaeva"))

person("varvara_onisimovna_kotaeva",
       mention("r1:Журавкино/57-7-81/1907/birth/m56/godmother", "varvara_onisimovna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1907/birth/m82/godmother", "varvara_onisimovna_kotaeva"))

person("vassa_onisimovna_kotaeva",
       mention("r1:Журавкино/57-4-1244/1915/birth/f4/godmother", "vassa_onisimovna_kotaeva"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f80/godmother", "vassa_onisimovna_kotaeva"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/21/bride", "vassa_onisimovna_kotaeva"))

# ai: Дочь Фёдора Игнатьевича Котаева: родилась 12.05.1903, умерла 10.12.1904, «полтора года».
person("elena_fedorovna_kotaeva",
       mention("r1:Журавкино/57-7-81/1903/birth/f50/child", "elena_fedorovna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1904/death/f43/deceased", "elena_fedorovna_kotaeva"))

person("anisja_aggeevna_kotaeva",
       mention("r1:Журавкино/57-4-1244/1915/birth/f4/mother", "anisja_aggeevna_kotaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/424/person", "anisja_aggeevna_kataeva"),
       name=Name(aliases=["Катаева"]))

person("anna_hrisanfovna_kotaeva",
       mention("r1:Журавкино/57-7-81/1905/birth/f37/mother", "anna_hrisanfovna_kotaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/422/person", "anna_hrisanfovna_kataeva"),
       name=Name(aliases=["Катаева"]))

person("melanija_leontievna_kotaeva",
       mention("r1:Журавкино/57-7-81/1905/birth/f25/mother", "melanija_leontievna_kotaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/368/person", "melanija_leontievna_kataeva"),
       name=Name(aliases=["Катаева"]))

person("akilina_ivanovna_suraeva",
       mention("r1:Журавкино/57-4-1244/1915/marriage/24/bride", "akilina_ivanovna_kotaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/783/person", "akilina_ivanovna_suraeva"))
