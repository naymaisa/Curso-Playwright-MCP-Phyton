import pytest
from playwright.sync_api import expect


@pytest.mark.e2e
def test_ct001_adesao_assinatura_sucesso(page):
    """
    CT001: Adesão de Assinatura com Sucesso (Fluxo Completo)
    
    Objetivo: Validar o fluxo de adesão bem-sucedido, desde a seleção do plano 
    até a confirmação do pagamento.
    """
    # Configurar navegador em modo headed para visualização
    page.set_viewport_size({"width": 1280, "height": 720})
    
    # Passo 1: Navegar para a página inicial e clicar em "Assinar Agora"
    page.goto('https://babyrefil.vercel.app')
    expect(page).to_have_title('BabyRefil - Clube de Assinatura de Fraldas')
    
    # Checkpoint: Validar que a página inicial carregou corretamente
    expect(page.get_by_role('heading', name='Fraldas e cuidados na sua porta.')).to_be_visible()
    
    # Clicar no botão "Assinar Agora" no header
    page.get_by_role('banner').get_by_role('link', name='Assinar Agora').click()
    
    # Checkpoint: Validar que foi direcionado para a página de seleção de planos
    expect(page).to_have_url('https://babyrefil.vercel.app/subscribe')
    expect(page.get_by_role('heading', name='Escolha o seu plano')).to_be_visible()
    
    # Validar que os três planos estão visíveis
    expect(page.get_by_text('Plano Essencial')).to_be_visible()
    expect(page.get_by_text('Plano Conforto')).to_be_visible()
    expect(page.get_by_text('Plano Completo')).to_be_visible()
    
    # Passo 2: Selecionar o plano "Essencial" e avançar
    page.get_by_role('button', name='Selecionar Plano').first.click()
    
    # Checkpoint: Validar que foi direcionado para a etapa de recorrência
    expect(page.get_by_text('Frequência da Entrega')).to_be_visible()
    expect(page.get_by_role('radiogroup')).to_be_visible()
    
    # Passo 3: Selecionar recorrência "Mensal" (já vem selecionado) e avançar
    expect(page.get_by_role('radio', name='Mensal A cada 30 dias')).to_be_checked()
    page.get_by_role('button', name='Avançar').click()
    
    # Checkpoint: Validar que foi direcionado para a etapa de dados pessoais
    expect(page.get_by_text('Seus Dados')).to_be_visible()
    expect(page.get_by_role('heading', name='Dados Pessoais')).to_be_visible()
    expect(page.get_by_role('heading', name='Endereço de Entrega')).to_be_visible()
    
    # Passo 4: Preencher dados pessoais
    page.get_by_role('textbox', name='Nome Completo').fill('João Silva')
    page.get_by_role('textbox', name='E-mail').fill('joao.silva@teste.com')
    page.get_by_role('textbox', name='Telefone').fill('11999999999')
    
    # Preencher dados do bebê
    page.get_by_role('textbox', name='Nome do Bebê').fill('Maria Silva')
    page.get_by_role('combobox', name='Idade do Bebê').click()
    page.get_by_role('option', name='0-3 meses').click()
    
    # Preencher endereço - CEP
    page.get_by_role('textbox', name='CEP').fill('04534-011')
    page.get_by_role('button', name='Buscar').click()
    
    # Aguardar campos de endereço serem preenchidos automaticamente
    expect(page.get_by_role('textbox', name='Rua')).to_have_value('Rua Joaquim Floriano')
    expect(page.get_by_role('textbox', name='Bairro')).to_have_value('Itaim Bibi')
    expect(page.get_by_role('textbox', name='Cidade')).to_have_value('São Paulo')
    expect(page.get_by_role('textbox', name='Estado')).to_have_value('SP')
    
    # Preencher número e complemento
    page.get_by_role('textbox', name='Número').fill('1000')
    page.get_by_role('textbox', name='Complemento (Opcional)').fill('17o andar')
    
    # Checkpoint: Validar que todos os campos obrigatórios estão preenchidos
    expect(page.get_by_role('textbox', name='Nome Completo')).to_have_value('João Silva')
    expect(page.get_by_role('textbox', name='E-mail')).to_have_value('joao.silva@teste.com')
    expect(page.get_by_role('textbox', name='Número')).to_have_value('1000')
    
    # Avançar para a etapa de pagamento
    page.get_by_role('button', name='Avançar').click()
    
    # Checkpoint: Validar que foi direcionado para a etapa de pagamento
    expect(page.get_by_text('Pagamento').first).to_be_visible()
    expect(page.get_by_text('Resumo do Pedido')).to_be_visible()
    expect(page.get_by_text('Plano Essencial')).to_be_visible()
    expect(page.get_by_text('mensal')).to_be_visible()
    expect(page.get_by_text('R$ 119,90/entrega')).to_be_visible()
    
    # Passo 5: Preencher dados do cartão Visa válido
    page.get_by_role('textbox', name='Número do Cartão').fill('4242424242424242')
    page.get_by_role('textbox', name='Nome no Cartão').fill('João Silva')
    page.get_by_role('textbox', name='Validade').fill('12/30')
    page.get_by_role('textbox', name='CVV').fill('182')
    page.get_by_role('textbox', name='CPF do Titular').fill('12345678900')
    
    # Checkpoint: Validar que os campos de pagamento estão preenchidos
    expect(page.get_by_role('textbox', name='Número do Cartão')).to_have_value('4242 4242 4242 4242')
    
    # Passo 6: Submeter o formulário de pagamento
    page.get_by_role('button', name='Finalizar Assinatura').click()
    
    # Checkpoint: Validar que o botão mudou para "Processando..."
    expect(page.get_by_role('button', name='Processando...')).to_be_visible()
    
    # Aguardar redirecionamento para a página de confirmação
    expect(page.get_by_role('heading', name='Assinatura confirmada!')).to_be_visible()
    
    # Checkpoint: Validar resultados esperados
    # 1. O pagamento foi processado com sucesso
    expect(page.get_by_text('Parabéns, João! Seu BabyRefil está a caminho.')).to_be_visible()
    
    # 2. O usuário foi redirecionado para a página de confirmação
    expect(page.get_by_text('Resumo do seu pedido')).to_be_visible()
    
    # 3. A página de confirmação exibe o resumo do plano
    expect(page.get_by_text('Plano Essencial')).to_be_visible()
    expect(page.get_by_text('mensal')).to_be_visible()
    
    # 4. Deve ser exibido o número do pedido no formato BR1761410590280 (ou similar)
    pedido_text = page.get_by_text('Pedido nº').text_content()
    assert 'BR' in pedido_text, f"Número do pedido não encontrado no formato esperado. Texto: {pedido_text}"
    assert len([c for c in pedido_text if c.isdigit()]) >= 13, "Número do pedido não tem formato válido"
    
    # Validar que a data estimada de entrega é exibida
    expect(page.get_by_text('Próxima Entrega')).to_be_visible()
    
    # Validar endereço de entrega na confirmação
    expect(page.get_by_text('Rua Joaquim Floriano, 1000')).to_be_visible()
    expect(page.get_by_text('Itaim Bibi, São Paulo - SP')).to_be_visible()
