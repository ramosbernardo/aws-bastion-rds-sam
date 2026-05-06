import boto3
import os

ec2 = boto3.client("ec2")

INSTANCE_ID = os.environ["INSTANCE_ID"]


def lambda_handler(event, context):
    action = event.get("action")

    if action == "start":
        ec2.start_instances(InstanceIds=[INSTANCE_ID])
        print(f"Bastion {INSTANCE_ID} iniciado")
        return {"status": "started", "instance": INSTANCE_ID}

    elif action == "stop":
        ec2.stop_instances(InstanceIds=[INSTANCE_ID])
        print(f"Bastion {INSTANCE_ID} parado")
        return {"status": "stopped", "instance": INSTANCE_ID}

    else:
        raise ValueError(f"Action inválida: {action}")
