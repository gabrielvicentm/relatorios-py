LISTAR_RELATORIO_MANUTENCOES = """
SELECT
    m.id,
    m.veiculo_id,
    ve.placa AS veiculo_placa,
    ve.modelo AS veiculo_modelo,
    m.tipo::text AS tipo,
    m.status::text AS status,
    m.descricao,
    COALESCE(m.oficina, '') AS oficina,
    COALESCE(m.km_na_manutencao, 0) AS km_na_manutencao,
    COALESCE(m.km_proxima_manutencao, 0) AS km_proxima_manutencao,
    COALESCE(m.custo, 0) AS custo,
    m.data_agendada,
    m.data_conclusao,
    COALESCE(m.observacoes, '') AS observacoes,
    COALESCE(m.data_conclusao::timestamp, m.data_agendada::timestamp, m.created_at) AS data_referencia
FROM manutencoes m
JOIN veiculos ve ON ve.id = m.veiculo_id
WHERE
    (%(data_de)s::date IS NULL OR COALESCE(m.data_conclusao, m.data_agendada, m.created_at::date) >= %(data_de)s::date)
    AND (%(data_ate)s::date IS NULL OR COALESCE(m.data_conclusao, m.data_agendada, m.created_at::date) <= %(data_ate)s::date)
    AND (%(veiculo_id)s::uuid IS NULL OR m.veiculo_id = %(veiculo_id)s::uuid)
ORDER BY data_referencia DESC, m.created_at DESC
"""
