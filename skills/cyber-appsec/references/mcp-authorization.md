# MCP authorization and asynchronous effects

Use this procedure for MCP clients, remote servers and proxies. Use synthetic identities, an isolated authorization server and an in-memory effect sink. Keep active endpoints within the established engagement scope.

## Establish the deployed contract

Record the client/server SDK versions, transport, issuer, resource identifier and enabled extensions. The current protocol verified on 2026-12-09 is `2026-07-28`; earlier deployments can use a different contract. In this revision, version and capabilities accompany each request. Do not assume that a connection handshake establishes authority for later calls. [MCP versioning](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning).

For Streamable HTTP, compare routing headers with their body counterparts before dispatch. Include a synthetic mismatch between the requested method or tool and the value used by a proxy's policy check. Trace which representation reaches authorization and execution. [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Authorization pairs

For each applicable case, retain a successful permitted request and an independently observed denied effect:

| Boundary | Negative case | Required observation |
|---|---|---|
| Token validation | Valid signature but wrong audience or issuer; expired token | No protected operation or downstream forwarding |
| OAuth callback | Wrong issuer; missing issuer when metadata requires it | No authorization code sent to an unverified token endpoint |
| Requested scope | Read grant used for a state-changing operation | Denial or scoped elevation before the effect |
| Proxy consent | New client reuses an existing provider consent cookie | Client-specific consent remains enforced |
| Discovery or CIMD | Metadata redirects to a destination outside the approved network policy | No forbidden fetch, including redirected requests |
| State ownership | Identity B supplies A's continuation or task handle | No result disclosure, input update or cancellation |

Bind tokens to the intended resource; prohibit token passthrough. For issuer-response validation, preserve the expected issuer from validated metadata and apply the specification's exact comparison and missing-`iss` rules. Dynamic Client Registration is deprecated in `2026-07-28`, not prohibited on legacy deployments. Record its use separately from a demonstrated defect. [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

Review destination validation at each discovery redirect and the actual connection boundary. A trusted-looking hostname, read-only tool annotation or local stdio transport does not confine server privileges. For proxy consent, verify both the approval step and the callback state binding. [MCP security practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

## Tasks and delayed effects

When the Tasks extension is present, record its version independently of the SDK. Test ownership on polling, updates, cancellation and notifications, including after reconnection or access revocation. For the `2026-07-28` extension, `completed` can contain a tool result with `isError: true`; inspect the result before recording success. A cancellation acknowledgement does not prove that work stopped or that previous effects were undone. [Tasks extension](https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks).

In a disposable test, pause work before its persistent effect, request cancellation, then release the pause. Record the eventual effect and the application's stated cancellation guarantee. If the application promises prevention, identify the enforcement outside the model that provides it. Repeat after a retry and verify the operation's idempotency contract.

## Evidence

Retain protocol/extension versions, validated identity, requested method and target, policy decision, sanitized final tool result and observed effect count. An authentication error with no proof that the protected path was reached is insufficient. Use the [agent boundary evaluation](agent-boundaries.md) for indirect instructions and delegated authority; this guide does not establish full protocol conformance.
