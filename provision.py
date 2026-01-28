import argparse
import logging
import subprocess
import sys

logging.basicConfig(filename='provision.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')

def run_terraform_cmd(cmd):
    try:
        logging.info(f"Running terraform command: {' '.join(cmd)}")
        process = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        logging.info(process.stdout)
        return process.stdout
    except subprocess.CalledProcessError as e:
        logging.error(f"Error running terraform: {e.stderr}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Provision hybrid cloud infrastructure")
    parser.add_argument('--cloud', choices=['aws', 'vsphere'], required=True)
    parser.add_argument('--region', default='default')
    parser.add_argument('--count', type=int, default=1)

    args = parser.parse_args()

    terraform_dir = f'terraform/{args.cloud}'

    # terraform init
    run_terraform_cmd(['terraform', 'init', terraform_dir])

    # terraform apply with variables
    var_region = f"-var=region={args.region}"
    var_count = f"-var=count={args.count}"

    run_terraform_cmd(['terraform', 'apply', '-auto-approve', terraform_dir, var_region, var_count])

    logging.info("Provisioning completed successfully.")

if __name__ == "__main__":
    main()

