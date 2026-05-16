LISTAR_RELATORIO_LUCRO_POR_VIAGEM = """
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
        v.origem_cidade,
        v.origem_uf,
        v.destino_cidade,
        v.destino_uf,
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
        COALESCE(SUM(a.valor_total), 0) AS custo_combustivel,
        COALESCE(SUM(a.litros), 0) AS total_litros
    FROM abastecimentos a
    JOIN filtered_trips ft ON ft.id = a.viagem_id
    GROUP BY a.viagem_id
),
vehicle_trip_counts AS (
    SELECT
        veiculo_id,
        COUNT(*) AS total_viagens_veiculo
    FROM filtered_trips
    GROUP BY veiculo_id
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
    ft.id,
    ft.data_saida,
    ft.status,
    ft.motorista_id,
    ft.motorista_nome,
    ft.veiculo_id,
    ft.placa AS veiculo_placa,
    ft.modelo AS veiculo_modelo,
    ft.cliente_id,
    ft.cliente_nome,
    ft.origem_cidade,
    ft.origem_uf,
    ft.destino_cidade,
    ft.destino_uf,
    ROUND(COALESCE(ft.km_percorridos, 0), 2) AS km_percorridos,
    ROUND(COALESCE(ft.valor_frete, 0), 2) AS valor_frete,
    ROUND(COALESCE(tf.custo_combustivel, 0), 2) AS custo_combustivel,
    ROUND(COALESCE(tf.total_litros, 0), 2) AS litros_consumidos,
    ROUND(COALESCE(mv.custo_manutencao, 0) / NULLIF(vtc.total_viagens_veiculo, 0), 2) AS custo_manutencao_rateado,
    ROUND(COALESCE(tf.custo_combustivel, 0) + (COALESCE(mv.custo_manutencao, 0) / NULLIF(vtc.total_viagens_veiculo, 0)), 2) AS custo_total,
    ROUND(ft.valor_frete - (COALESCE(tf.custo_combustivel, 0) + (COALESCE(mv.custo_manutencao, 0) / NULLIF(vtc.total_viagens_veiculo, 0))), 2) AS lucro_viagem,
    ROUND(((ft.valor_frete - (COALESCE(tf.custo_combustivel, 0) + (COALESCE(mv.custo_manutencao, 0) / NULLIF(vtc.total_viagens_veiculo, 0)))) / NULLIF(ft.valor_frete, 0)) * 100, 2) AS margem_lucro_percentual
FROM filtered_trips ft
LEFT JOIN trip_fuel tf ON tf.viagem_id = ft.id
LEFT JOIN maintenance_by_vehicle mv ON mv.veiculo_id = ft.veiculo_id
LEFT JOIN vehicle_trip_counts vtc ON vtc.veiculo_id = ft.veiculo_id
ORDER BY lucro_viagem DESC, ft.data_saida DESC
"""
