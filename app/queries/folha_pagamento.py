LISTAR_RELATORIO_FOLHA_PAGAMENTO = """
SELECT
    f.id AS funcionario_id,
    f.nome,
    COALESCE(f.cargo, '') AS cargo,
    COALESCE(f.setor, '') AS setor,
    f.tipo_contrato::text AS tipo_contrato,
    f.data_admissao,
    f.data_demissao,
    f.status::text AS status_funcionario,
    f.tipo_pagamento::text AS tipo_pagamento,
    COALESCE(f.banco, '') AS banco,
    COALESCE(f.agencia, '') AS agencia,
    COALESCE(f.conta, '') AS conta,
    f.tipo_conta::text AS tipo_conta,
    COALESCE(f.chave_pix, '') AS chave_pix,
    COALESCE(f.email, '') AS email,
    COALESCE(f.telefone, '') AS telefone,
    (m.id IS NOT NULL) AS is_motorista,
    (fp.id IS NOT NULL) AS registro_existente,
    COALESCE(fp.status::text, 'aberta') AS status_folha,
    COALESCE(fp.salario_base_snapshot, COALESCE(f.salario_base, 0)) AS salario_base_snapshot,
    COALESCE(fp.valor_hora_extra_snapshot, COALESCE(f.valor_hora_extra, 0)) AS valor_hora_extra_snapshot,
    COALESCE(fp.vale_alimentacao_snapshot, COALESCE(f.vale_alimentacao, 0)) AS vale_alimentacao_snapshot,
    COALESCE(fp.outros_descontos_snapshot, COALESCE(f.outros_descontos, 0)) AS outros_descontos_snapshot,
    COALESCE(fp.dias_faltas, 0) AS dias_faltas,
    COALESCE(fp.dias_atestado, 0) AS dias_atestado,
    COALESCE(fp.dias_ferias, 0) AS dias_ferias,
    COALESCE(fp.dias_afastamento, 0) AS dias_afastamento,
    COALESCE(fp.horas_extras_50, 0) AS horas_extras_50,
    COALESCE(fp.horas_extras_100, 0) AS horas_extras_100,
    COALESCE(fp.horas_adicional_noturno, 0) AS horas_adicional_noturno,
    COALESCE(fp.bonus, 0) AS bonus,
    COALESCE(fp.comissoes, 0) AS comissoes,
    COALESCE(fp.outros_proventos, 0) AS outros_proventos,
    COALESCE(fp.adiantamentos, 0) AS adiantamentos,
    COALESCE(fp.desconto_inss, 0) AS desconto_inss,
    COALESCE(fp.desconto_irrf, 0) AS desconto_irrf,
    COALESCE(fp.desconto_vale_transporte, 0) AS desconto_vale_transporte,
    COALESCE(fp.descontos_manuais, 0) AS descontos_manuais,
    COALESCE(fp.observacoes, '') AS observacoes_folha,
    fp.pago_em,
    fp.created_at AS folha_criada_em,
    fp.updated_at AS folha_atualizada_em
FROM funcionarios f
LEFT JOIN motoristas m ON m.id = f.id
LEFT JOIN funcionario_folha_mensal fp
  ON fp.funcionario_id = f.id
 AND fp.competencia = %(competencia)s::date
WHERE
    (%(search)s = '' OR f.nome ILIKE '%%' || %(search)s || '%%' OR COALESCE(f.cargo, '') ILIKE '%%' || %(search)s || '%%' OR COALESCE(f.setor, '') ILIKE '%%' || %(search)s || '%%')
    AND (%(status_funcionario)s = '' OR f.status::text = %(status_funcionario)s)
    AND (%(status_folha)s = '' OR COALESCE(fp.status::text, 'aberta') = %(status_folha)s)
ORDER BY f.nome ASC
"""
