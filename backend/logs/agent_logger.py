def log_agent(agent, latency, input_payload, output_payload):
    print({
        "agent": agent,
        "latency_sec": latency,
        "input_snapshot": input_payload,
        "output_snapshot": output_payload
    })
