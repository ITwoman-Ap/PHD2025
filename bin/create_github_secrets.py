import os
import base64
import requests
import json
import jwt
import subprocess
import time
import tempfile
from base64 import b64encode
from nacl import encoding, public
from dotenv import load_dotenv

def update_env_variable(name, value, path='.env'):
    if not os.path.exists(path):
        print(f"Error: The file {path} does not exist.")
        return

    with open(path, 'r') as file:
        lines = file.readlines()

    variable_exists = False
    with open(path, 'w') as file:
        for line in lines:
            if line.startswith(f"{name}="):
                file.write(f"{name}={value}\n")
                variable_exists = True
            else:
                file.write(line)

        if not variable_exists:
            file.write(f"{name}={value}\n")

def get_public_key(owner, repo, token):
    url = f"https://api.github.com/repos/{owner}/{repo}/actions/secrets/public-key"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 404:
        raise ValueError(f"Repository '{repo}' not found. Please check the repository name and owner.")
    response.raise_for_status()
    return response.json()

def encrypt_secret(public_key, secret_value):
    public_key = public.PublicKey(public_key.encode('utf-8'), encoding.Base64Encoder())
    sealed_box = public.SealedBox(public_key)
    encrypted = sealed_box.encrypt(secret_value.encode('utf-8'))
    return b64encode(encrypted).decode('utf-8')

def create_secret(owner, repo, token, secret_name, encrypted_value, key_id):
    url = f"https://api.github.com/repos/{owner}/{repo}/actions/secrets/{secret_name}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "encrypted_value": encrypted_value,
        "key_id": key_id
    }
    response = requests.put(url, headers=headers, json=data)
    response.raise_for_status()

def get_folder_id():
    terraform_dir = os.path.join(os.getcwd(), "terraform")
    result = subprocess.run(
        ["terraform", "output", "-json", 'folder_id'],
        check=True,
        capture_output=True,
        text=True,
        cwd=terraform_dir
    )
    output_value = json.loads(result.stdout)
    return output_value


def create_authorized_key(folder_id, sa_name):
    # https://yandex.cloud/ru/docs/iam/operations/iam-token/create-for-sa
    with tempfile.NamedTemporaryFile(mode='w+', delete=True) as tmp:

        subprocess.run([
                'yc', '--folder-id', folder_id,
                'iam', 'key', 'create', '--service-account-name', sa_name,
                '--output', tmp.name
        ])

        obj = tmp.read()

    obj = obj.encode('utf-8')
    obj = base64.b64encode(obj)
    return obj.decode('utf-8')

def main():
    load_dotenv()

    owner = os.getenv("GITHUB_OWNER")
    github_token = os.getenv("GITHUB_PAT")
    repo = os.getenv("GITHUB_REP")

    if not github_token or not repo:
        raise ValueError("GITHUB_PAT and GITHUB_REP environment variables must be set.")

    public_key_info = get_public_key(owner, repo, github_token)
    public_key = public_key_info['key']
    key_id = public_key_info['key_id']

    folder_id = get_folder_id()
    sa_name = os.getenv("TF_VAR_sa_name")
    value = create_authorized_key(folder_id, sa_name)
    update_env_variable('AUTHORIZED_KEY', value)
    load_dotenv()

    with open('.env', 'r') as file:
        lines = file.readlines()

    i = 0
    while i < len(lines):
        if lines[i].startswith('# github-secret'):
            i += 1
            if i < len(lines):
                key, value = lines[i].split('=', 1)
                key = key.strip()
                value = value.strip()
                encrypted_value = encrypt_secret(public_key, value)
                create_secret(owner, repo, github_token, key, encrypted_value, key_id)
        i += 1

if __name__ == "__main__":
    main()
