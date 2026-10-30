# Email avatar analysis API | AvatarLookup

Synchronous single and batch Email avatar analysis for email addresses.

- Product: https://avatarlookup.com/products/email_profile
- API documentation: https://avatarlookup.com/api-docs
- Get an API key: https://avatarlookup.com/register?utm_source=github&utm_medium=referral&utm_campaign=avatarlookup_email-avatar-profile-api
- Base URL: `https://avatarlookup.com`; authentication: `X-API-Key`.
- Public product code: `email_profile`.

## Request

Use the public product code shown above in service_type. Internal upstream service names are not valid public product codes.

```bash
curl -X POST 'https://avatarlookup.com/api/v1/check' \
  -H 'X-API-Key: YOUR_API_KEY' \
  -H 'Content-Type: application/json' \
  -d '{"service_type":"email_profile","identifier":"user@example.com"}'
```

## Determined response

```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "service_type": "email_profile",
    "identifier": "user@example.com",
    "registered": true,
    "avatar": true,
    "avatar_url": "https://cdn.example.com/avatar.jpg",
    "category": "individual portrait",
    "age": 27,
    "gender": "male",
    "skin_color": "unknown",
    "hair_color": "black"
  }
}
```

Result attributes are **directly under `data`**, not under `extra`. Internal `provider` and `profile_available` fields are not exposed. A successful response uses `code=0`; an error is not a negative result.

| Field | Meaning |
|---|---|
| `registered` | Returned product signal. |
| `avatar` | Whether an avatar is available. |
| `avatar_url` | Public avatar URL when available; an empty value does not reveal a private image. |
| `category` | Image category estimated from the avatar. |
| `age` | Integer estimate; omitted when undetermined. |
| `gender` | Gender presentation estimated from the avatar. |
| `skin_color` | Skin-tone estimate derived from the avatar. |
| `hair_color` | Hair-colour estimate derived from the avatar. |

Image attributes are algorithmic estimates, not verified facts about a person. String attributes may be `unknown` or empty; `age` is an integer and is omitted when undetermined. Do not use estimates for high-impact decisions or unauthorized profiling.

For an ordered batch of 1–100 identifiers, POST `/api/v1/batch-check` with `service_type` and `identifiers`. Each result carries `identifier` and `exists`. Only `exists=true` has a determined result; `exists=false` is undetermined, not a negative. Only successful items are charged. The batch must finish within 300 seconds or fails without partial results and is fully refunded. Python/Node.js use `MODE=batch` and a configurable 330-second client timeout; their default is one single check.

## Errors and limits

The default per-user concurrency budget is five in-flight requests. Only one synchronous batch runs at a time. `40000`/`40001` are request or input errors, `40100` invalid key, `40200` insufficient balance, `42200` undetermined and uncharged, `42900`/`42901` rate/concurrency limits, and `50300` maintenance. Honor `Retry-After`. Do not automatically repeat a potentially billed request after an uncertain network timeout.

`GET /api/v1/balance` returns `data.balance_micros` (1,000,000 = USD 1). See [current pricing](https://avatarlookup.com/pricing); prices are not hard-coded here.

## Examples and resources

Seven server-side examples: [Python](examples/python), [Node.js](examples/nodejs), [Go](examples/go), [Java](examples/java), [C#](examples/csharp), [PHP](examples/php), [Shell](examples/shell). Follow each language README. Python and Node.js support single or batch mode; other clients demonstrate the request shown in their source.

Read `AVATARLOOKUP_API_KEY` from the server environment. Never commit it or expose it in browser code. Only submit identifiers/images you are authorized to process.

- Product: https://avatarlookup.com/products/email_profile
- Documentation: https://avatarlookup.com/api-docs
- Registration: https://avatarlookup.com/register?utm_source=github&utm_medium=referral&utm_campaign=avatarlookup_email-avatar-profile-api
- OpenAPI: [openapi.yaml](openapi.yaml)
- License: [MIT](LICENSE)

*Last reviewed: 2026-10-30 · Maintained by AvatarLookup.*
