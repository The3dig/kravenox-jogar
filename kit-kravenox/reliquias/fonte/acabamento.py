# Do desenho grande ao ícone das relíquias: o mesmo acabamento dos equipamentos, com a cor de halo de cada uma.
#   python3 acabamento.py PASTA_DOS_PNG PASTA_DE_SAIDA [nome ...]
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); CODIGO = open(os.path.join(AQUI, '..', '..', 'equipamentos', 'fonte', 'acabamento.py')).read()
HALOS = '''casulo_larvamae b08a48 no_petrificado 7a8a50 coracao_cristalizado c03040 glandula_brasa d0581c mascara_sentinela 8a94a8 pinca_rei c0381c
fio_carrasco a02020 selo_branco c8c0a8 lanterna_guardiao 5a90e0 gota_fonte d09a3c espelho_rio 3a9ab0 presa_alfa a88450
chave_portao 8a7a60 cadeado_carcereiro 6a7690 brasa_guardada d0581c trombeta_arauto c8923e lasca_gelo_vazio 4a90e0 capuz_carrasco 8a7c68
garganta_vigia 7a4cd8 eco_partido 4ab0d8 urna_cinza_fria 8a90a0 coracao_sentinela b08a48 fuso_tecela 6a4cd8 coroa_ossos_calados b0a070
olho_nao_pisca b0b830 sino_silencio 9ab0d8 diapasao_som 5aa8d8 linha_boca a03848 vela_sombra 6a3cf0 dedo_silencio 9a9ab0
broca_escavador 8a7a60 ovo_rubro d02818 bolsa_acido 7ac020 presa_serpente 3f9d62 dente_boca_vazio 7a4cd8 sonho_coisa 4a8ac0
osso_esquecido a8905a lagrima_lamento 4a9ae0 selo_sarcofago b03828 machado_cepo a06a38 frasco_alagado 3f9d72 rosa_cristal d02840
raiz_esquecimento 8a5ad0 flor_gelo 5ab0e0 elo_condenado d8501c coroa_sem_nome c8923e
pena_sexta_asa 7a4cd8 pagina_em_branco c8a868 tinteiro_escriba 4a5ac0 lasca_ultimo_mundo 5a78e0 ultima_linha d8a040 dado_caos 8a4cf0
badalo_rachado 8a4cf0 cinza_gigante c8602c semente_trono 7a3cf0
fragmento_silencio b0b8c8 fossil_verme d08830 olho_noite d82818 estandarte_campeao 8a5ae0 medalhao_meiodia e0a030 medalhao_meianoite 6a78e0
estilhaco_fortaleza 5a9ae0 prisma_eco 6ab0f0 vela_cripta d8903c picareta_capataz b07038 estrela_cadente 5a90ff bandeira_invasor c03020 bussola_orlo c89a48'''.split()
CODIGO = CODIGO.replace("def le(f):", "HALO.update(RELIQUIAS)\ndef le(f):", 1).replace("def icone(", "PERTO.update(DE_PERTO)\ndef icone(", 1)
# correntes e cordões compridos deixavam o objeto miúdo na mochila: o ícone de 128 chega mais perto
exec(compile(CODIGO, 'acabamento.py', 'exec'), {'__name__': '__main__', 'RELIQUIAS': dict(zip(HALOS[::2], HALOS[1::2])), 'DE_PERTO': {'presa_alfa': .29, 'medalhao_meiodia': .28, 'medalhao_meianoite': .28, 'brasa_guardada': .22, 'lanterna_guardiao': .20, 'badalo_rachado': .14}})
