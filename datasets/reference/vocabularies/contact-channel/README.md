# Construct-X Contact Channels

Current graph: `https://w3id.org/constructx/vocab/contact-channel`. [Turtle 0.2.0](versions/w3id/0.2.0.ttl) · [Previous publication 0.1.1](versions/0.1.1.ttl).

Controlled reference vocabulary for communication channels of `conx-contact:ContactMethod`.

## Version 0.2.0

Included channels:

- `contact-channel:email`
- `contact-channel:phone`
- `contact-channel:mobilePhone`
- `contact-channel:fax`
- `contact-channel:website`
- `contact-channel:messenger`
- `contact-channel:socialProfile`
- `contact-channel:postalAddress`

Postal contact methods do not reference address components directly; they reference a `conx-addr:LocationAssignment` through `conx-contact:usesLocationAssignment`.
