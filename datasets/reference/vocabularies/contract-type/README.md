# Construct-X Contract Types

Current graph: `https://w3id.org/constructx/vocab/contract-type`. [Turtle 0.2.0](versions/w3id/0.2.0.ttl) · [Previous publication 0.1.0](versions/0.1.0.ttl).

Version 0.2.0 supplies bilingual values for the optional `hasContractType` property.
For example, a builder's agreement to construct a school can use `construction`
and the subcontract for electrical design can use `design`.
A mixed agreement may use several values.

| Local name | English | German |
| --- | --- | --- |
| `works` | Works contract | Werkvertrag |
| `construction` | Construction contract | Bauvertrag |
| `design` | Design contract | Planungsvertrag |
| `service` | Service contract | Dienstleistungsvertrag |
| `supply` | Supply contract | Liefervertrag |
| `rental` | Rental contract | Mietvertrag |
| `framework` | Framework agreement | Rahmenvertrag |

The [vocabulary](contract-type.ttl) defines the terms. The
[Contract module](../../../../modules/core/contract/README.md) defines their class and use.
