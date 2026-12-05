# Vortex14+ / post-5.18-vortex13 write-up hunt (operator-approved 2026-12-05 05:56Z)

Standing per-pass task: search EVERY reachable source for vortex14+ (Bad Encryption)
and post-5.18 vortex13 writeups/transcripts/solutions. Log every search with date +
result. Findings verbatim; analyze against the live box before acting.

| # | Date (UTC) | Source | Query/URL | Result |
|---|---|---|---|---|
| 1 | 2026-12-05 06:00Z | wayback CDX | overthewire.org/wargames/vortex* (all snapshots) | FOUND: archived level pages for vortex14 "Bad Encryption" + vortex15/16 descriptions. vortex14 page: traffic-analysis crypto level, `>` server→client / `<` client→server, "divide and conquer", "symmetric or asymmetric?" - matches live box. |
| 2 | 2026-12-05 06:05Z | GitHub repo search | vortex wargame overthewire (14 repos) | No repo covers L13+. All stop at L0-L8 (antoinet 2012 L8, maket000 2018 L2, rk700 2014 L15 IN POSTS not repo). |
| 3 | 2026-12-05 06:08Z | rk700.github.io repo | _posts vortex*.md | **FOUND: rk700 vortex14 + vortex15 writeups (2014)** - the ONLY known L14/15 writeups. Details logged below. |
| 4 | 2026-12-05 06:10Z | pullpush reddit | vortex14 / overthewire vortex | No vortex14 Reddit posts (only gundeals noise; 4 general vortex posts 2014-2017, all L0-L3). |
| 5 | 2026-12-05 06:20Z | OTW Discord | discord.gg/855d2a6 | Server live ("OverTheWire", 27911 members, support server). NOT searchable without a logged-in Discord client - operator-channel only. |
| 6 | 2026-12-05 06:22Z | wayback CDX | l3ouu4n9.net | IA CDX flaky ("Temporarily Offline" pages interleaved); DNS for l3ouu4n9.net dead live. RETRY pending. |

## FINDING: rk700 vortex14 writeup (2014-09-18) - verbatim key points
Source: https://rk700.github.io/2014/09/18/vortex14/ (raw: github.com/rk700/rk700.github.io _posts/2014-09-18-vortex14.md)
- The level provides a FILE: a hexdump of server<->client communication.
- Traffic direction determined by < / > markers: server->client, client->server, server->client (marker = newline + </> + space; otherwise ciphertext).
- First hypothesis (XOR of first server packet as key) FAILED.
- Observed: corresponding ciphertext chars of the 2nd and 3rd exchanges share the same high bit - same-key stream cipher suspected.
- Algorithm identified as RC4 (author recognized it from an APT writeup).
- Method: xxd -r the hexdump back to binary; two INDEPENDENT RC4 instances (S-box state changes per decrypt); key = 8 bytes "\x50\xdb\x5b\x09\x6c\xce\xf6\x98"; plaintexts decrypted.
- KEY IMPLICATION FOR THE LIVE BOX: vortex14 on the current lab is the traffic-analysis level; if the lab serves the same hexdump-style data over a TCP service, the solve is: capture the exchange, restore binary, detect RC4 (same-key reuse across two streams, high-bit correlation), recover key, decrypt both directions. NOTE rk700's key was for the 2014 file, NOT necessarily the current box - must analyze live data first.

## FINDING: rk700 vortex15 writeup (2014-09-21) - verbatim key points
Source: https://rk700.github.io/2014/09/21/vortex15/
- Two files given: the encryptor binary + an encrypted file.
- cipher[i] = key[i%8] XOR (~plain[i]) - 8-byte repeating-key XOR of the bitwise-complement.
- Encrypted file is tar.Z (compress format); password 8 bytes, A-Z only.
- Solve: assume tar.Z header bytes known, XOR-derive per-position candidate key chars (A-Z filter), then brute-force the small candidate space checking uncompress output (magic "ZQ" confirmed 2 bytes; candidates e.g. [SBKT][QED][AQ]D[CBS][AZJ] -> tiny search).
- On the live box: vortex15 ("Weak Encryption") description matches exactly ("the password is 8-bytes long and contains values between A and Z").

## Where each future writeup hunt should look next
- l3ouu4n9.net via wayback CDX (when IA recovers) - second classic author.
- GitHub gist search (needs web UI mirror; API code search requires auth).
- mayadevbe.me blog - has OTW writeups (natas etc); no vortex14 snapshot found yet.
- hackerdna.com / medium - not yet checked this pass.
- OTW Discord (#wargames channel) - operator client required.
