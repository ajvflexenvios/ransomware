import os
import pyaes

def decrypt_file(encrypted_file_path, key):
    """
    Descriptografa um arquivo usando AES-CTR
    """
    try:
        # Verificar se o arquivo está criptografado
        if not encrypted_file_path.endswith('.ransomwaretroll'):
            return False
        
        # Abrir o arquivo criptografado
        with open(encrypted_file_path, "rb") as file:
            encrypted_data = file.read()
        
        # Criar o objeto AES no modo CTR
        aes = pyaes.AESModeOfOperationCTR(key)
        
        # Descriptografar os dados
        decrypt_data = aes.decrypt(encrypted_data)
        
        # Nome do arquivo original (remover extensão .ransomwaretroll)
        original_file_name = encrypted_file_path.replace('.ransomwaretroll', '')
        
        # Salvar o arquivo descriptografado
        with open(original_file_name, "wb") as new_file:
            new_file.write(decrypt_data)
        
        # Remover o arquivo criptografado
        os.remove(encrypted_file_path)
        
        print(f"[OK] Arquivo descriptografado: {encrypted_file_path} -> {original_file_name}")
        return True
        
    except Exception as e:
        print(f"[ERRO] Falha ao descriptografar {encrypted_file_path}: {e}")
        return False

def decrypt_directory(directory_path, key):
    """
    Descriptografa todos os arquivos .ransomwaretroll de um diretório
    """
    count = 0
    
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)
            if file_path.endswith('.ransomwaretroll'):
                if decrypt_file(file_path, key):
                    count += 1
    
    # Remover nota de resgate
    note_path = os.path.join(directory_path, 'README_RANSOM.txt')
    if os.path.exists(note_path):
        os.remove(note_path)
        print("[INFO] Nota de resgate removida")
    
    return count

def main():
    print("="*60)
    print("   RANSOMWARE EDUCACIONAL - DECRYPTER (PyAES)")
    print("="*60)
    
    # Chave fixa para demonstração
    key = b"testeransomwares"
    
    print(f"\n[INFO] Chave de descriptografia: {key.decode('utf-8')}")
    
    # Diretório alvo
    target_dir = input("\n[?] Diretório para descriptografar (padrão: ./): ") or "./"
    
    if not os.path.exists(target_dir):
        print("[ERRO] Diretório não encontrado!")
        return
    
    # Confirmar operação
    print(f"\n[!] ATENÇÃO: Todos os arquivos .ransomwaretroll em '{target_dir}' serão descriptografados!")
    confirm = input("[?] Continuar? (s/N): ")
    
    if confirm.lower() != 's':
        print("[INFO] Operação cancelada.")
        return
    
    # Descriptografar arquivos
    print(f"\n[INFO] Iniciando descriptografia em: {target_dir}")
    count = decrypt_directory(target_dir, key)
    
    print(f"\n[SUCESSO] {count} arquivos descriptografados!")
    print("[INFO] Todos os arquivos foram recuperados com sucesso!")

if __name__ == "__main__":
    main()
