LISTAR_RELATORIO_CUSTOS = """
WITH filtered_trips AS (
    SELECT
        v.id,
        v.motorista_id,
        f.nome AS motorista_nome,
        v.veiculo_id,
        ve.placa,
        ve.modelo,
        COALESCE(v.cliente_id::text, '') AS cliente_id,
        COALESCE(c.nome, '') AS cliente_nome,
        v.data_saida,
        v.status::text AS status,
        COALESCE(v.valor_frete, 0) AS valor_frete,
        COALESCE(v.km_final - v.km_inicial, 0) AS km_percorridos
    FROM viagens v
    JOIN motoristas m ON m.id = v.motorista_id
    JOIN funcionarios f ON f.id = m.id
    JOIN veiculos ve ON ve.id = v.veiculo_id
    LEFT JOIN clientes c ON c.id = v.cliente_id
    WHERE
        (%(data_de)s::date IS NULL OR v.data_saida >= %(data_de)s::date)
        AND (%(data_ate)s::date IS NULL OR v.data_saida < (%(data_ate)s::date + INTERVAL '1 day'))
        AND (%(motorista_id)s::uuid IS NULL OR v.motorista_id = %(motorista_id)s::uuid)
        AND (%(veiculo_id)s::uuid IS NULL OR v.veiculo_id = %(veiculo_id)s::uuid)
        AND (%(cliente_id)s::uuid IS NULL OR v.cliente_id = %(cliente_id)s::uuid)
),
trip_fuel AS (
    SELECT
        a.viagem_id,
        COALESCE(SUM(a.valor_total), 0) AS custo_combustivel
    FROM abastecimentos a
    JOIN filtered_trips ft ON ft.id = a.viagem_id
    GROUP BY a.viagem_id
),
maintenance_by_vehicle AS (
    SELECT
        m.veiculo_id,
        COALESCE(SUM(m.custo), 0) AS custo_manutencao
    FROM manutencoes m
    WHERE
        (%(data_de)s::date IS NULL OR COALESCE(m.data_conclusao, m.data_agendada, m.created_at::date) >= %(data_de)s::date)
        AND (%(data_ate)s::date IS NULL OR COALESCE(m.data_conclusao, m.data_agendada, m.created_at::date) <= %(data_ate)s::date)
        AND (%(veiculo_id)s::uuid IS NULL OR m.veiculo_id = %(veiculo_id)s::uuid)
        AND EXISTS (SELECT 1 FROM filtered_trips ft WHERE ft.veiculo_id = m.veiculo_id)
    GROUP BY m.veiculo_id
)
SELECT
    ft.veiculo_id,
    ft.placa AS veiculo_placa,
    ft.modelo AS veiculo_modelo,
    COUNT(*) AS total_viagens,
    COUNT(*) FILTER (WHERE ft.status = 'concluida') AS viagens_concluidas,
    COUNT(DISTINCT ft.motorista_id) AS total_motoristas,
    COUNT(DISTINCT NULLIF(ft.cliente_id, '')) AS total_clientes,
    ROUND(COALESCE(SUM(ft.km_percorridos), 0), 2) AS total_km,
    ROUND(COALESCE(SUM(ft.valor_frete), 0), 2) AS total_frete,
    ROUND(COALESCE(SUM(tf.custo_combustivel), 0), 2) AS custo_combustivel,
    ROUND(COALESCE(MAX(mv.custo_manutencao), 0), 2) AS custo_manutencao,
    ROUND(COALESCE(SUM(tf.custo_combustivel), 0) + COALESCE(MAX(mv.custo_manutencao), 0), 2) AS custo_total,
    ROUND(COALESCE(SUM(ft.valor_frete), 0) - (COALESCE(SUM(tf.custo_combustivel), 0) + COALESCE(MAX(mv.custo_manutencao), 0)), 2) AS lucro_operacional,
    ROUND((COALESCE(SUM(tf.custo_combustivel), 0) + COALESCE(MAX(mv.custo_manutencao), 0)) / NULLIF(COUNT(*), 0), 2) AS custo_medio_por_viagem
FROM filtered_trips ft
LEFT JOIN trip_fuel tf ON tf.viagem_id = ft.id
LEFT JOIN maintenance_by_vehicle mv ON mv.veiculo_id = ft.veiculo_id
GROUP BY ft.veiculo_id, ft.placa, ft.modelo
ORDER BY custo_total DESC, ft.placa ASC
"""
