LISTAR_RELATORIO_VIAGENS = """
SELECT
    v.id,
    v.motorista_id,
    f.nome AS motorista_nome,
    v.veiculo_id,
    ve.placa AS veiculo_placa,
    v.cliente_id,
    c.nome AS cliente_nome,
    v.origem_cidade,
    v.origem_uf,
    v.destino_cidade,
    v.destino_uf,
    v.data_saida,
    v.data_chegada_prevista,
    v.data_chegada_real,
    v.distancia_km,
    v.valor_frete,
    v.km_inicial,
    v.km_final,
    v.status
FROM viagens v
JOIN motoristas m ON m.id = v.motorista_id
JOIN funcionarios f ON f.id = m.id
JOIN veiculos ve ON ve.id = v.veiculo_id
LEFT JOIN clientes c ON c.id = v.cliente_id
WHERE
    (%(data_saida_de)s::date IS NULL OR v.data_saida >= %(data_saida_de)s::date)
    AND (%(data_saida_ate)s::date IS NULL OR v.data_saida < (%(data_saida_ate)s::date + INTERVAL '1 day'))
    AND (%(motorista_id)s::uuid IS NULL OR v.motorista_id = %(motorista_id)s::uuid)
    AND (%(veiculo_id)s::uuid IS NULL OR v.veiculo_id = %(veiculo_id)s::uuid)
    AND (%(cliente_id)s::uuid IS NULL OR v.cliente_id = %(cliente_id)s::uuid)
    AND (%(status)s::text IS NULL OR v.status::text = %(status)s::text)
ORDER BY v.data_saida DESC
"""
