# hunter-ops-b cloud digest — 2026-12-28 14:34:52 UTC

## sourcify_new.yml  run=52315922265 completed/success 2026-12-28T14:31:34Z
## sourcify new bsc (chain 56): 40 newest verified
  | verifiedAt | address | match |
  | 2026-12-28T14:29:34Z | `0x895069D30f7c980fA2851E35EfE3a80737EAf622` | exact_match |
  | 2026-12-28T14:29:21Z | `0xa201CAb3B25aaaFa74124C6BD1F5A0F18D7656eA` | exact_match |
  | 2026-12-28T14:25:18Z | `0x262708Cd580114D59D4B459459884dc744713909` | exact_match |
  | 2026-12-28T14:25:01Z | `0x7dd0C0A432D83e6e5845C2c3Bbf4F9463D8B7eBa` | exact_match |
  | 2026-12-28T14:05:05Z | `0x26aAB775C28Dd4AfD1ea152d91e0c42045F45919` | exact_match |
  | 2026-12-28T14:04:50Z | `0xd9A2b5236C8d5B09f8057AfFe4D50B6740eDc047` | exact_match |
  | 2026-12-28T13:54:23Z | `0xD6cD64A5eA6030E040e8766205962dAa61cfaa0d` | exact_match |
  | 2026-12-28T13:53:22Z | `0x035F68190E8601F9b2C74D799d900dB88A807F41` | exact_match |
  | 2026-12-28T13:50:50Z | `0x127245F0249d0b8C9C28d03020F1aE2aAE4FB005` | exact_match |
  | 2026-12-28T13:50:48Z | `0xE1119c70C50C9488C0a428E16Efb04FeAc46D01f` | exact_match |
  | 2026-12-28T13:50:46Z | `0x6F907d892f441C5074d343B7E477C743e71148Df` | exact_match |
## sourcify new avalanche (chain 43114): 40 newest verified
## sourcify new ethereum (chain 1): 40 newest verified
## sourcify new base (chain 8453): 40 newest verified
## sourcify new polygon (chain 137): 40 newest verified
## sourcify new arbitrum (chain 42161): 40 newest verified
## sourcify new optimism (chain 10): 40 newest verified

## tvl_drop.yml  run=52316153619 completed/success 2026-12-28T14:32:52Z
## tvl_drop d1: 2 protocols with change_1d <= -25.0% and tvl >= 5000000
  | protocol | chain | category | tvl_usd | d1% |
  | Morpho Midnight (`morpho-midnight`) | Multi-Chain | Lending | 92605747 | -48.0 |
  | HashKey Exchange (`hashkey-exchange`) | Multi-Chain | CEX | 374903936 | -35.2 |
## tvl_drop h1: 0 protocols with change_1h <= -25.0% and tvl >= 5000000
  | protocol | chain | category | tvl_usd | h1% |

## yields_anomaly.yml  run=52316268731 completed/success 2026-12-28T14:33:31Z
## yields_anomaly big_tvl tvl>=50M (pools=18956, selected=335)
  | pool | project | chain | symbol | tvlUsd | apy | apyBase | apyReward | ilRisk | meta |
  | `b2e5aa92-2b36-5dc3-919b-2503cbfc3e1a` | dedust | TON | GOVNO-GRAM | 46767386435 | 0.00 | 0 | None | yes |  |
  | `78259b6c-0001-5b58-800c-0eb2c2168be1` | dedust | TON | DEANON-GRAM | 33549925984 | 3.59 | 3.58609 | None | yes |  |
  | `6ee9ff76-a7d1-55d6-a80b-5e003e25d10b` | dedust | TON | DUST-ICTN | 31971655328 | 7.25 | 7.24765 | None | yes |  |
  | `bb24568c-ce04-54ed-a05d-03fc37ea0b4f` | dedust | TON | STTON-HYDRA | 31141934653 | 0.00 | 0 | None | yes |  |
  | `048c16b7-12f0-5487-8e51-4e789b9ed323` | dedust | TON | NOT-AIC | 30114904702 | 3.29 | 3.28815 | None | yes |  |
  | `71c8c6f9-bff2-5146-b3b4-4d901289e738` | dedust | TON | DFC-GRAM | 29809702369 | 0.00 | 0 | None | yes |  |
  | `27d474fb-2a3b-5c3c-acab-5889559173af` | dedust | TON | JETTON-HYDRA | 29712523288 | 0.00 | 0 | None | yes |  |
  | `fe0e3206-cc22-598b-aab1-5a45ac655fb8` | dedust | TON | UNIC-ANON | 28800750373 | 33.71 | 33.71415 | None | yes |  |
  | `65d6678b-0d63-57f5-9bbe-b0df84c31d12` | dedust | TON | ARBUZ-UNIC | 28669723864 | 49.61 | 49.61468 | None | yes |  |
  | `466af398-ebe9-5436-9111-5c4e81106c8a` | dedust | TON | CTIDAO-DUST | 28238549947 | 5.37 | 5.36933 | None | yes |  |
  | `ae957264-f8d6-533b-8a53-6faa381e9a4b` | dedust | TON | PLANKTON-HYDRA | 25275120552 | 0.00 | 0 | None | yes |  |
## yields_anomaly high_apy tvl>=1000000 apy>=100 (pools=18956, selected=15)

## whale_flows.yml  run=52316225720 completed/success 2026-12-28T14:33:17Z
## whale_flows arbitrum: no watchlist addresses
## whale_flows base: no watchlist addresses
## whale_flows ethereum: 0 large transfers in blocks 26729382..26729442 (watch=19 addrs, chunk_fails=0)
  | block | token | amount | from | to |

## liquidation_scan.yml  run=52315894228 completed/success 2026-12-28T14:31:24Z

## upgrade_watch.yml  run=52316184481 completed/success 2026-12-28T14:33:03Z
## upgrade_watch base: 2 Upgraded events in blocks 76389796..76390096
  | block | proxy | new impl | tx |
  | 76389949 | `0x638882c7c4ab53536716468ba02e7cb9575a46ec` | `0x813d4a8747f5f2f67510f7ff364a6a46450ca2f0` | `0x26555c37ea5770816dfa80f29b52f894f092a9b6dd127392582a280a17a16f92` |
  | 76390042 | `0x21e00bd57293a17467f454c4e32efc034df2a428` | `0x000100abaad02f1cfc8bbe32bd5a564817339e72` | `0x81be2ba1fc08badabeac36038def73acc0d9a091a62bee3afa57abbbffb97940` |
## upgrade_watch optimism: 0 Upgraded events in blocks 161434508..161434808
  | block | proxy | new impl | tx |
## upgrade_watch polygon: 1 Upgraded events in blocks 99841616..99841916
  | block | proxy | new impl | tx |
  | 99841691 | `0xca08db968a75ff457c4dd37367d41045a70614af` | `0x9c6e09bc32d1e012dcaa2623e66d2cc9860c1aed` | `0x412ff43528becd209f46c1b7c6737e8720af792b135308221196d5c101b90790` |
## upgrade_watch arbitrum: 0 Upgraded events in blocks 537466445..537466745
  | block | proxy | new impl | tx |
## upgrade_watch bsc: 0 Upgraded events in blocks 142000304..142000604
  | block | proxy | new impl | tx |
## upgrade_watch ethereum: 51 Upgraded events in blocks 26729141..26729441
  | block | proxy | new impl | tx |
  | 26729158 | `0x4244dad732d746f7619236275d908bac91c3dc4f` | `0xaaf16358336a5e292b1d70057f99c3f2e8241c63` | `0x82c072c4985144f63c23e247e4997ac4ec59b2a31826b60c6a3713625c005da7` |
  | 26729179 | `0x7070df185b3aaf4f745baac2c3a56e056a0db1cd` | `0x000100abaad02f1cfc8bbe32bd5a564817339e72` | `0x0450f394f281b1c8d586d8e6569b2f1a561528b00e41418dd8fe626ce263e267` |
  | 26729183 | `0x8a9c00db41ae994a7dc93cb94c8e9b3aca42c74c` | `0xaaf16358336a5e292b1d70057f99c3f2e8241c63` | `0x74e5c77b98afd6838dae4baef984703548c5c9f260c491f179682746cd65be39` |
## upgrade_watch avalanche: 1 Upgraded events in blocks 104301915..104302215

## approvals.yml  run=52316844978 queued/ 2026-12-28T14:36:42Z
