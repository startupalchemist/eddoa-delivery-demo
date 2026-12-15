# Solution brief

## Business scenario

A delivery owner reviews evidence before releasing a change. This is an illustrative governance mapping pending validation against the EDDOA source document.

## Workflow

Evidence capture → gate checks → hold or ready decision

## Acceptance criteria

- The evaluation endpoint accepts a JSON request and returns a decision or calculated result.
- Invalid input returns HTTP 400.
- Business logic is isolated in app.py and covered by unit tests.

## Local API demonstration

Run `python3 server.py`, then in another terminal run

```bash
curl -X POST http://127.0.0.1:8080/evaluate -H 'Content-Type: application/json' -d '{"evidence":{"requirements":true,"validation":true,"owner_approval":false}}'
```

## Delivery considerations

This local demonstration has no authentication or persistent storage. Production implementation would require access controls, audit logging, integration tests and stakeholder acceptance.
