import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.chrome.options import Options 
from webdriver_manager.chrome import ChromeDriverManager
import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- CONFIGURAÇÕES DE ACESSO ---
# 0. Credenciais da plataforma Minha Effecti
USUARIO = "licitacao5@emigeodonto.com.br"
SENHA = "13mar2012"
SITE_LOGIN = "https://minha.effecti.com.br/#/login" 

# 1. URL de destino que você quer recarregar (página após o login)
URL_DA_PAGINA = "https://minha.effecti.com.br/#/monitorar"  

# 2. Intervalo de recarga em segundos
INTERVALO_RECARGA_SEGUNDOS = 600

# --- SELETORES ADICIONAIS ---
BOTAO_FINALIZAR = (By.XPATH, "//a[@data-role='end' and contains(text(), 'Finalizar')]")
OCULTAR_LICITACOES = (By.ID, "monitorar-toggle-bids-list")

# --- INICIALIZAÇÃO DO SELENIUM E NAVEGADOR ---
try:
    # 1. Configurar o serviço do driver (Chrome)
    print("Configurando o ChromeDriver (download/verificação automática)...")
    servico = Service(ChromeDriverManager().install())
    
    # --- CONFIGURAÇÃO DE OPÇÕES DO CHROME ---
    chrome_options = Options()
    
    # 2. Desabilitar a solicitação de notificações do navegador
    chrome_options.add_experimental_option(
        "prefs", {"profile.default_content_setting_values.notifications": 2}
    )
    print("-> Configuração de opções: Solicitações de notificação desabilitadas.")
    # -------------------------------------------------------------------------
    
    # 3. Inicializar o navegador. Removendo maximize_window() para manter o tamanho
    # definido pelo usuário.
    driver = webdriver.Chrome(service=servico, options=chrome_options)
    # driver.maximize_window() # Removido para manter o tamanho definido pelo usuário
    
    # 4. Abrir a URL de login
    driver.get(SITE_LOGIN) 
    print(f"Página de login aberta: {SITE_LOGIN}")

    # 5. Inserir Credenciais e Fazer Login
    print("Tentando realizar o login...")
    
    time.sleep(3) 
    wait = WebDriverWait(driver, 30)

    # --- SELETORES DE LOGIN ---
    CAMPO_USUARIO = (By.NAME, "input-login") 
    CAMPO_SENHA = (By.NAME, "input-password") 
    BOTAO_LOGIN = (By.XPATH, "//a[contains(@class, 'login-btn') and contains(text(), 'Entrar')]")
    ELEMENTO_POS_LOGIN = (By.XPATH, "//a[@href='#/monitorar']")
    
    # Espera e preenche o campo de usuário
    print("-> Buscando campo de Usuário...")
    user_field = wait.until(EC.visibility_of_element_located(CAMPO_USUARIO))
    user_field.send_keys(USUARIO)
    print("-> Usuário preenchido.")
    
    # Preenche o campo de senha
    print("-> Buscando campo de Senha...") 
    password_field = wait.until(EC.visibility_of_element_located(CAMPO_SENHA))
    password_field.send_keys(SENHA)
    print("-> Senha preenchida.")
    
    # Clica no botão de login
    print("-> Clicando no botão 'Entrar'...")
    login_button = wait.until(EC.element_to_be_clickable(BOTAO_LOGIN))
    login_button.click()
    print("-> Clique em 'Entrar' realizado.")
    
    # Adicionando uma pausa e forçando a navegação para a URL de destino
    time.sleep(5) 
    driver.get(URL_DA_PAGINA)
    print("-> Forçando navegação para a URL de monitoramento.")
    
    # Espera que o corpo da página esteja presente antes de procurar o elemento específico
    print("-> Aguardando carregamento da Página...")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, 'body')))

    # Espera que a página principal seja carregada verificando a PRESENÇA do link de monitoramento.
    print("-> Aguardando o link '#/monitorar'...")
    wait.until(EC.presence_of_element_located(ELEMENTO_POS_LOGIN))
    print("Login realizado com sucesso! Página de monitoramento carregada.")
    
    # 6. VERIFICAÇÃO E CLIQUE NO BOTÃO 'FINALIZAR'
    try:
        print("-> Verificando a existência e visibilidade do botão 'Finalizar'...")
        # Espera no máximo 10 segundos para o botão aparecer 
        finalizar_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BOTAO_FINALIZAR)
        )
        finalizar_button.click()
        print("-> Botão 'Finalizar' encontrado e clicado com sucesso.")
        # Pausa para o processamento do clique
        time.sleep(3)
        
    except:
        # Se o botão não for encontrado ou não estiver visível após o timeout, o script segue em frente.
        print("-> Botão 'Finalizar' não encontrado ou não está visível. Prosseguindo.")
    
    # 6. VERIFICAÇÃO E CLIQUE NO BOTÃO 'OCULTAR_LICITACOES'
    try:
        print("-> Verificando a existência e visibilidade do botão 'OCULTAR_LICITACOES'...")
        # Espera no máximo 10 segundos para o botão aparecer 
        ocultar_licitacoes = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(OCULTAR_LICITACOES)
        )
        ocultar_licitacoes.click()
        print("-> Botão 'Ocultar Licitações' encontrado e clicado com sucesso.")
        # Pausa para o processamento do clique
        time.sleep(3)
        
    except:
        # Se o botão não for encontrado ou não estiver visível após o timeout, o script segue em frente.
        print("-> Licitações já estão  Ocultas. Prosseguindo.")
    
except Exception as e:
    print(f"ERRO CRÍTICO na Inicialização ou Login:")
    print(f"Detalhes: {e}")
    # Encerra o script em caso de falha na inicialização ou login
    sys.exit(1)

# --- LOOP PRINCIPAL DE RECARGA E MAXIMIZAÇÃO ---
print("\nIniciando o loop de recarga (sem maximização ou foco). Pressione Ctrl+C para parar.")

while True:
    try:
        # 1. Atraso/Espera
        print(f"\n--- {time.strftime('%H:%M:%S')} ---")
        print(f"Aguardando {INTERVALO_RECARGA_SEGUNDOS/60:.0f} minutos antes da próxima recarga...")
        time.sleep(INTERVALO_RECARGA_SEGUNDOS)
        
        # 2. Garante que o Selenium está focado na aba principal
        driver.switch_to.window(driver.current_window_handle)

        # 3. Recarregar a página
        driver.refresh()
        print("Página recarregada.")
               
        # Pausa para estabilização do sistema após o refresh
        time.sleep(2)
        
        # 4. RE-VERIFICAÇÃO E CLIQUE NO BOTÃO 'FINALIZAR' APÓS RECARGA
        try:
            print("-> Verificando botão 'Finalizar' após a recarga...")
            finalizar_button = WebDriverWait(driver, 5).until( 
                EC.visibility_of_element_located(BOTAO_FINALIZAR)
            )
            finalizar_button.click()
            print("-> Botão 'Finalizar' encontrado e clicado com sucesso após recarga.")
            time.sleep(3)
        except:
            print("-> Botão 'Finalizar' não encontrado após a recarga. Prosseguindo.")
        
        # 5. RE-VERIFICAÇÃO E CLIQUE NO BOTÃO 'OCULTAR_LICITACOES' APÓS RECARGA
        try:
            print("-> Verificando a existência e visibilidade do botão 'OCULTAR_LICITACOES'...")
            ocultar_licitacoes = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(OCULTAR_LICITACOES)
            )
            ocultar_licitacoes.click()
            print("-> Botão 'Ocultar Licitações' encontrado e clicado com sucesso.")
            time.sleep(3)
            
        except:
            print("-> Licitações já estão  Ocultas. Prosseguindo.")
            
    except KeyboardInterrupt:
        print("\nScript interrompido pelo usuário (Ctrl+C).")
        break
        
    except Exception as e:
        print(f"\nERRO CRÍTICO NO LOOP: Ocorreu um problema, possivelmente o navegador foi fechado: {e}")
        break

# --- FINALIZAÇÃO ---
try:
    driver.quit()
    print("Navegador fechado.")
except:
    pass
print("Script finalizado com sucesso.")