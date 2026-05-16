LISTAR_RELATORIO_COMBUSTIVEL = """
SELECT
    a.id,
    COALESCE(a.viagem_id::text, '') AS viagem_id,
    a.veiculo_id,
    ve.placa AS veiculo_placa,
    ve.modelo AS veiculo_modelo,
    a.motorista_id,
    f.nome AS motorista_nome,
    COALESCE(v.cliente_id::text, '') AS cliente_id,
    COALESCE(c.nome, '') AS cliente_nome,
    a.registrado_em,
    a.tipo_combustivel::text AS tipo_combustivel,
    a.km_atual,
    a.litros,
    a.valor_por_litro,
    a.valor_total,
    COALESCE(a.fornecedor, '') AS fornecedor,
    COALESCE(v.origem_cidade || '/' || v.origem_uf, '') AS origem,
    COALESCE(v.destino_cidade || '/' || v.destino_uf, '') AS destino,
    COALESCE(v.status::text, '') AS status_viagem
FROM abastecimentos a
JOIN veiculos ve ON ve.id = a.veiculo_id
JOIN motoristas m ON m.id = a.motorista_id
JOIN funcionarios f ON f.id = m.id
LEFT JOIN viagens v ON v.id = a.viagem_id
LEFT JOIN clientes c ON c.id = v.cliente_id
WHERE
    (%(data_de)s::date IS NULL OR a.registrado_em >= %(data_de)s::date)
    AND (%(data_ate)s::date IS NULL OR a.registrado_em < (%(data_ate)s::date + INTERVAL '1 day'))
    AND (%(motorista_id)s::uuid IS NULL OR a.motorista_id = %(motorista_id)s::uuid)
    AND (%(veiculo_id)s::uuid IS NULL OR a.veiculo_id = %(veiculo_id)s::uuid)
    AND (%(cliente_id)s::uuid IS NULL OR v.cliente_id = %(cliente_id)s::uuid)
ORDER BY a.registrado_em DESC, a.created_at DESC
"""
