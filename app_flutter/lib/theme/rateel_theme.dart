import 'package:material_ui/material_ui.dart';
import '../core/review.dart';

/// Design tokens of the glassy gamified line (dark). Every value is sampled
/// from the ChatGPT references by the critic (docs/flutter/screens/04-side-nav/
/// critic-v1.md) and listed in docs/flutter/DESIGN-SYSTEM.md. Screens use these
/// names only; they never hard-code a colour.
class RateelColors {
  // Backgrounds
  static const bgTop = Color(0xFF063728);
  static const bgBottom = Color(0xFF00281C);
  static const panelTop = Color(0xFF053627);
  static const panelMid = Color(0xFF012E20);
  static const panelBottom = Color(0xFF00281C);

  /// 4 px light bevel on the left edge of the rail / panel.
  static const edgeBevel = [
    Color(0xFF1B4E37),
    Color(0xFF295F45),
    Color(0xFF134732),
  ];

  // Gold
  static const gold = Color(0xFFF2B623);
  static const goldRim = Color(0xFFF2B132);
  static const goldHighlight = Color(0xFFFFDA6B);
  static const goldEdge = Color(0xFFDAA42A);
  static const amber = Color(0xFFE2A51E); // count bubbles, active disc
  static const amberPill = Color(0xFFEDB120); // count pills in the open menu
  static const ringLine = Color(0xFFD8C35A);
  static const goldTintRow = Color(0xFF3B4C1F); // selected row fill (flat)
  static const iconDisc = Color(
    0xFF1E361B,
  ); // disc behind the selected menu icon
  static const iconRing = Color(0xFFECBE3B);

  // Glass (outline-only on the dark panel)
  static const rowRim = Color(0xFF245843);
  static const tileRim = Color(0xFF1C4E38);
  static const menuTileRim = Color(0xFF184C35);
  static const divider = Color(0xFF2C5845);

  // Content
  static const cream = Color(0xFFF4EAD0);
  static const iconCream = Color(0xFFFCF1D0);
  static const label = Color(0xFFFFFDF5);
  static const closeWhite = Color(0xFFF7F8F8);
  static const hamburger = Color(0xFFEFEACF);
  static const countText = Color(0xFF132C1A);
  static const activeGlyph = Color(0xFF06291C);

  // Screen 03, courses (sampled from reference 03, critic-v1 of 03-courses).
  // Proposed tokens: the owner confirms them with the screen.
  static const contentTop = Color(0xFF07362A);
  static const contentBottom = Color(0xFF00271D);
  static const contentLift = Color(0xFF002D23);
  static const cardTop = Color(0xFF033428);
  static const cardMid = Color(0xFF012F25);
  static const cardLow = Color(0xFF023126);
  static const cardBottom = Color(0xFF053F30);
  static const cardRim = Color(0xFF27654F); // locked card rim, 4 px, middle
  static const cardRimTop = Color(0xFF2F6954);
  static const cardRimBottom = Color(0xFF559174);
  static const cardContact = Color(0xFF00160C); // 1 px line under the card
  static const cardPattern = Color(0xFF2E6A4C);
  static const cardRimDark = Color(0xFF144837); // outer edge of the rim
  // Course in progress: muted gold rim, 4 px (reference 03).
  static const cardRimGold = Color(0xFFC69F3D);
  static const cardRimGoldInner = Color(0xFFD3A436);
  // Small gold glyphs (star, play): vertical gradient.
  static const glyphGoldTop = Color(0xFFFFD556);
  static const glyphGoldBottom = Color(0xFFEFB527);
  static const pathLine = Color(0xFFD1A93C);
  static const pathNode = Color(0xFFFCC24A);
  static const progressTrack = Color(0xFF265343);
  static const progressFill = Color(0xFFEBB335);
  static const playFill = Color(0xFF43552A);
  static const lockDisc = Color(0xFF01261E);
  static const lockRim = Color(0xFF1A533F);
  static const lockGlyph = Color(0xFFEDE3CB);
  static const pillFill = Color(0xFF062D20);

  // Screen 05, units (sampled from reference 05). Proposed tokens.
  static const unitRing = Color(0xFFEAAA16); // open unit ring, 0.42u
  static const unitRingLocked = Color(0xFFC29A33); // locked unit ring
  static const unitDiscTop = Color(0xFF104631);
  static const unitDiscMid = Color(0xFF053C27);
  static const unitDiscBottom = Color(0xFF013524);
  static const unitMosqueTint = Color(0xCC3C5426); // srcATop, 80%
  static const unitDiscRim = Color(0xFF154F37);
  static const unitDiscEdge = Color(0xFF0B422A); // lit edge of the glass disc
  // Ring rims (critic v2): lit at the top and bottom, deeper on the sides.
  static const unitRingSide = Color(0xFFF8BC2C);
  static const unitRingTopBottom = Color(0xFFFFD54A);
  static const unitRingLockedSide = Color(0xFFB98F2C);
  static const unitRingLockedTop = Color(0xFFFBE068);
  static const unitRingLockedBottom = Color(0xFFFDC849);
  static const unitRingEdge = Color(0xFF002316);
  static const playCream = Color(0xFFF2D784);
  static const playCreamTop = Color(0xFFF4E1A8);
  static const playGlyph = Color(0xFF013321);
  static const badge = Color(0xFFE5A416);
  static const badgeTop = Color(0xFFF8C343);
  static const badgeText = Color(0xFF062016);
  static const unitIconTop = Color(0xFFF6E6B4);
  static const unitIconBottom = Color(0xFFE2C680);
  static const padlockTop = Color(0xFF2E8A5E);
  static const padlockBottom = Color(0xFF1B6644);
  static const padlockRim = Color(0xFFE8CF86);
  static const girihLine = Color(0xFF2F6B3C); // U6 background lattice
  static const unitLine = Color(0xFFC9A23A); // line between units, 100%
  static const unitDiamond = Color(0xFFECAB1C);
  static const unitDiamondMid = Color(0xFFF2B32C);
  static const unitDiamondTop = Color(0xFFFFE76D);
  static const unitLineEdge = Color(0xFF00261A);
  static const unitCornerTop = Color(0xFFF3B526);
  static const unitCornerBottom = Color(0xFFC98816);
  // Header arch of screen 05, gold along the stroke (critic v3).
  static const archEnd = Color(0xFFCB9C31);
  static const archTail = Color(0xFFEEAA21);
  static const archShoulder = Color(0xFFF9CA32);
  static const archApex = Color(0xFFFFCA32);
  // Title divider (screens 03, 05): brightest next to the diamond.
  static const dividerEndClear = Color(0x00B2983A);
  static const dividerEnd = Color(0xFFB2983A);
  static const dividerMid = Color(0xFFEFC246);
  static const dividerPeak = Color(0xFFF8D053);
  // Screen 06, lessons (sampled from reference 06). Proposed tokens.
  static const lessonIconMuted = Color(
    0xFF4F7E5E,
  ); // locked lesson icon (critic v1 A3)
  static const lessonIconTop = Color(0xFFFFD95A); // lesson icon gold, top
  static const lessonIconBottom = Color(0xFFF2B623);
  // Variant B (original Angular look, improved): filled gold active card.
  static const origGoldTop = Color(0xFFF1C23E);
  static const origGoldBottom = Color(0xFFD9A11C);
  static const origCardText = Color(0xFF13261A);
  static const origGlass = Color(
    0xFF123F2E,
  ); // glass card, Angular rgba(27,67,50)

  // Screen 02 (lesson top bar), owner 2026-11-24.
  /// Veil over a paused lesson (Angular's strong veil, with blur 0.55u).
  static const lessonVeil = Color(0x7300140E);

  /// Soft light at the leading edge of the gold fill in the capsule.
  static const lessonBarLight = Color(0xFFFFF3C2);

  // Screen 11 (leaderboard), sampled from reference 11. Provisional: conflict
  // K2 in docs/flutter/STYLE-CONFLICTS.md (owner decides at the end).
  /// The user's own row / pinned bar: green, brighter than the rows.
  static const meRowTop = Color(0xFF195826);
  static const meRowMid = Color(0xFF0A4523);
  static const meRowBottom = Color(0xFF04361B);

  /// Leaderboard text cream, brighter/warmer than `titleCream` (owner
  /// 2026-11-24: brightness as the reference). Conflict K9.
  static const leaderText = Color(0xFFFFFBDC);

  /// Leaderboard title in the ribbon: warm gold-cream (reference #F5E9B4).
  /// Conflict K10 with the screen-title gradient titleTop → titleBottom.
  static const leaderTitleTop = Color(0xFFF8F0C6);
  static const leaderTitleBottom = Color(0xFFF1DFA2);

  // Leaderboard golds measured on reference 11 (owner 2026-11-24: "the gold
  // brightness must match the reference"). Conflicts K1, K3, K6, K7, K8, K11.
  static const leaderRimEdge = Color(0xFFA89C48);
  static const leaderRimCore = Color(0xFFFCE75A);
  static const leaderRimLight = Color(0xFFFFF878);
  static const leaderRimCoreBright = Color(0xFFF8F27D);
  static const leaderRimLightBright = Color(0xFFFFFFA8);
  static const leaderRimThin = Color(0xCCCFC57A);
  static const leaderDivider = [
    Color(0xFFDDD88B),
    Color(0xFFFFFFB8),
    Color(0xFFE7E091),
  ];
  static const leaderTab = [
    Color(0xFF9D7514),
    Color(0xFFBE8E19),
    Color(0xFFE5A71C),
    Color(0xFFEAAC1F),
    Color(0xFFFDE66E),
  ];
  static const leaderBg = Color(0xFF00251C);
  static const leaderHeader = Color(0xFF01251A);
  static const leaderBgCentre = Color(0xFF02291F);
  static const leaderRow = [
    Color(0xFF02281C),
    Color(0xFF052B1D),
    Color(0xFF0E371E),
  ];
  static const leaderRowEdge = Color(0xFF0C3B2D);
  static const leaderRowLight = Color(0xFF89A87F);
  static const leaderDisc = [
    Color(0xFFEBAE1D),
    Color(0xFFEDAB15),
    Color(0xFFF2B827),
  ];
  static const leaderDiscRim = Color(0xFFF6E17A);
  static const leaderStar = [Color(0xFFF0B42C), Color(0xFFF4B81C)];

  // Screen 07 (video lesson), sampled from reference 07 (`07-lezione-video`,
  // `reference-playing`). Conflicts V1–V4 in docs/flutter/STYLE-CONFLICTS.md.
  /// Background: radial, lighter in the centre (V1, vs contentTop/Bottom).
  static const videoBgCentre = Color(0xFF012D22);
  static const videoBgEdge = Color(0xFF01261D);

  /// «تخطي» glass pill: dark green fill, thin gold rim with a soft glow (V2).
  static const videoSkipFill = Color(0xFF033223);
  static const videoSkipFillEdge = Color(0xFF062E1F);
  static const videoSkipRim = Color(0xFFE6A533);

  /// Player frame: thin bright gold rim, gold glow (V3).
  static const videoPlayerRimTop = Color(0xFFF5C958);
  static const videoPlayerRimSide = Color(0xFFF5AB32);

  /// Progress line under the player (V4).
  static const videoTrack = Color(0xFF687538);
  static const videoFill = Color(0xFFF1B53E);
  static const videoFillEnd = Color(0xFFEDAC37);
  static const videoKnob = Color(0xFFFDF1DA);

  /// Divider under the title: gold peak next to the diamond.
  static const videoDivider = Color(0xFFE7B142);
  static const videoDividerEnd = Color(0xFFB59135);
  static const leaderAvatarRim = [
    Color(0xFFFEFEC6),
    Color(0xFFF6C840),
    Color(0xFFFEE476),
  ];
  static const leaderAvatarInner = Color(0xFFD49302);
  static const leaderTabSeparator = Color(0xFF93985F);
  static const leaderTabLeft = Color(0xFF8A6514); // shaded left edge
  static const leaderTabRight = Color(0xFFFFC738); // lit right rim
  static const leaderTabOutlineLeft = Color(0xFF595722);
  static const leaderTabOutlineRight = Color(0xFFEEE695);
  static const leaderRing = Color(0xFFFCD542);
  static const leaderLattice = Color(
    0xFFD9A632,
  ); // reference lines #D29F20…#E0B040

  /// Modulates the gold art (medals, coins, avatars) to the reference's
  /// warmer, slightly darker gold (#FCBA2D → #F3B02E, #FED210 → #F6BB2C).
  static const leaderArtTone = Color(0xFFF8E6D8);

  // Screen 27, badges (measured on 27-badges/reference.webp). Panels use the
  // screen-11 gold rim (leaderRim*); tiles and tabs use the confirmed glass rims (tileRim, rowRim; owner 2026-11-27).
  static const badgePanelTop = Color(0xFF07361F); // left panel, lit top
  static const badgePanelMid = Color(0xFF033421);
  static const badgePanelBottom = Color(0xFF012F1D);
  static const badgeTileFill = Color(0xFF05311E);
  static const badgeTileGlow = Color(
    0xFF29491C,
  ); // olive halo of the selected tile
  static const badgeRewardTop = Color(0xFF0F401D);
  static const badgeRewardBottom = Color(0xFF0C3C1E);
  static const badgeRewardRim = Color(0xFFB9A646);
  static const badgeBarTrack = Color(0xFF053920);
  static const badgeBarRim = Color(0xFF8E9A55);
  static const badgeArchLine = Color(
    0xFFD9C455,
  ); // faint inner arch, drawn at 28%

  // Screen 13, achievements (sampled from 13-achievements/reference.webp).
  // «Earned» green: new token, 10's «correct» green is not as bright (conflict N3).
  static const achDoneGreen = Color(0xFF2FCB6A);
  static const achDoneStrip = Color(0xFF22B25A);
  static const achPillFill = Color(0xFF04291D);
  static const achTabBar = Color(0xFF03281C);
  // Screen 13 redesign (2026-11-28, `screens/13-achievements/redesign-*`):
  // values sampled on the references; the rest reuses 03 / 27 / 31 tokens.
  // Conflicts in STYLE-CONFLICTS.md (N5–N8).
  static const achArchGold = Color(0xFFF2C24E); // arch line over the emblem
  static const achLockedFill = Color(0xFF1C3424); // locked card, greyer green
  static const achLockedRim = Color(0xFF6E7D70);
  static const achLockedArch = Color(0xFF8E9A8F);
  static const achSpent = Color(0xFFE8624E); // «-20» of the points tab
  static const achMosque = Color(0xFF2B6A49); // header mosque, brighter green
  // Light theme (references `*-light.webp`, with the 31 light tokens).
  static const achLPanelTop = Color(0xFFFFFBF5);
  static const achLPanelBottom = Color(0xFFFDF3E6);
  static const achLRimEdge = Color(0xFFC9A35A); // critic v1: darker rim
  static const achLRimCore = Color(0xFFEBC56A);
  static const achLRimLight = Color(0xFFFFF1CC);
  static const achLTabBar = Color(0xFFFDF4E8);
  static const achLTabRim = Color(0xFFE8D3BC);
  static const achLDoneFill = Color(0xFFF3F9E7);
  static const achLDoneRim = Color(0xFF86B85D); // critic v1
  static const achLDoneInk = Color(0xFF2F9A4A);
  static const achLLockedFill = Color(0xFFF5EFE9);
  static const achLLockedRim = Color(0xFFD8CEC4);
  static const achLLockedArch = Color(0xFFBDB2A6);
  static const achLBarTrack = Color(0xFFEFE5DA);
  static const achLBonusFill = Color(0xFFFFF2D8);
  static const achLSpentFill = Color(0xFFFFEAE2);
  static const achLSpentRim = Color(0xFFF0AE9F);
  static const achLSpent = Color(0xFFD9473A);
  static const achLInkSoft = Color(0xFF8A6B4E); // dates, «المجموعة n / 14»
  // Critic v1 (2026-11-28), «adjusted target»: the reference's finish moved
  // slightly toward the flatter app style (2–3 stops, one soft glow).
  static const achCardTop = Color(0xFF08472A); // edge-lit card fill
  static const achCardMid = Color(0xFF023823);
  static const achCardBottom = Color(0xFF08442A);
  static const achDoneRimOuter = Color(0xFF5E9A48);
  static const achDoneRimInner = Color(0xFFA6D27C);
  static const achDoneText = Color(0xFF2EC85C);
  static const achDoneStripBright = Color(0xFF35D95E);
  static const achPillTop = Color(0xFFF9D03A); // active tab pill
  static const achPillBottom = Color(0xFFEDA613);
  static const achLPillTop = Color(0xFFFFF3B0);
  static const achLPillBottom = Color(0xFFFCC63E);
  static const achLPillInk = Color(0xFF4A2A0C);
  static const achLProgRim = Color(0xFFB98E35);
  static const achLProgRimLight = Color(0xFFFFEEC8);
  static const achLLockedTileRim = Color(0xFFE3CBA4);
  static const achLCardShadow = Color(0x1F8A5A22); // 12 %

  // Screen 14, coming soon (measured on 14-in-arrivo.webp).
  /// Darkens the owner's background (#02331F-ish) to the reference (#062A21).
  static const soonBgTone = Color(0xFFE0D8D8);
  static const soonTitle = Color(0xFFFFFFE4); // titles, cream
  static const soonTitleGold = Color(0xFFF5B71F); // second title line
  static const soonSubtitle = Color(0xFFFFFFFF);
  static const soonText = Color(0xFFEFFFE6); // card descriptions
  static const soonRule = Color(0xFFF9C44C); // short rule under card titles
  static const soonCardTop = Color(0xFF09332A);
  static const soonCardBottom = Color(0xFF0B382B);
  static const soonCardRim = Color(0xFF3F7558);

  // Screen 23 settings, measured on `23-impostazioni.webp`.
  static const setRimTop = Color(0xFFF9F59E); // card rim, pale gold (top)
  static const setRimSide = Color(0xFFEFCC5D); // card rim (sides, bottom)
  static const setRimGlow = Color(0xFFF3D567);
  static const setCardTop = Color(0xFF14532B); // lit top edge inside the rim
  static const setCardMid = Color(0xFF02331F);
  static const setCardBottom = Color(0xFF00321F);
  static const setLine = Color(0xFF5E8A6C); // row separator (light half)
  static const setLineDark = Color(0xFF002510); // row separator (dark half)
  static const setLabel = Color(0xFFFFFFDF);
  static const setMuted = Color(0xFFB9CBB0);
  static const setPillRim = Color(0xFFDEDC8A);
  static const setPillFill = Color(0xFF073B26);
  static const setGoldTop = Color(0xFFFDC146);
  static const setGoldBottom = Color(0xFFE8A51F);
  static const setKnob = Color(0xFFF8EBC0);
  static const setKnobOff = Color(0xFFB9C3A6);
  static const setDanger = Color(0xFFE17A6F); // «إعادة ضبط التقدم» rim

  // Screen 08 (reading lesson), sampled from `screens/08-reading-lesson/
  // reference-{dark,light}.webp` and `reference-panel.png`. Built with the
  // reference values (conflicts R1–R6 in docs/flutter/STYLE-CONFLICTS.md).
  // Dark.
  static const readBgCentre = Color(0xFF013024);
  static const readBgEdge = Color(0xFF002B21);
  static const readToolFill = Color(0xFF01362A);
  static const readToolRimTop = Color(0xFF3E7055);
  static const readToolRimBottom = Color(0xFF2E5E45);
  static const readSeparator = Color(0xFF6A9574);
  static const readCardTop = Color(0xFF174C2E);
  static const readCardMid = Color(0xFF033B2C);
  static const readCardBottom = Color(0xFF013729);
  static const readCardRim = Color(0xFFF7E27A); // core of the rim
  static const readCardRimSide = Color(0xFFD4B44A);
  static const readShelf = Color(0xFF175D44); // faint line under the card
  static const readDiscFill = Color(0xFF184832); // «A» disc
  static const readDiscRim = Color(0xFF2A5C40);
  static const readCounterRim = Color(0xFF8E9A55); // «8 / 1» pill, olive gold
  // Toolbar rings (moon, ‹ ›, «8 / 1»): thin, dark olive at the top, light
  // gold at the bottom, faint glow.
  static const readRingTop = Color(0xFF8C7A2C);
  static const readRingBottom = Color(0xFFF7D660);
  static const readCounterRimBottom = Color(0xFFFBEFA0);
  static const readADiscTop = Color(0xFF2F6448);
  static const readADiscRim = Color(0xFF5A8A6C);
  static const readDotOff = Color(0xFF3E6942);
  static const readDotDone = Color(0xFF5F7440);
  static const readDotOn = Color(0xFFFBC950);
  static const readLattice = Color(0xFFB09A3C); // lattice tile tint (dark)
  // Light (the same screen with the moon toggle, reference-light).
  static const readLBgCentre = Color(0xFFF9F1E3);
  static const readLBgEdge = Color(0xFFFBF2E5);
  static const readLToolFill = Color(0xFFF6EDE0);
  static const readLToolRimTop = Color(0xFFFEF9EE);
  static const readLToolRimBottom = Color(0xFFE9DCCB);
  static const readLSeparator = Color(0xFFDCC7B0);
  static const readLCardTop = Color(0xFFFBF3E9);
  static const readLCardMid = Color(0xFFFCF5EA);
  static const readLCardBottom = Color(0xFFFDF6EC);
  static const readLCardRim = Color(0xFFE6D6C2);
  static const readLCardRimSide = Color(0xFFCBAC93);
  static const readLShelf = Color(0xFFEAE3D5);
  static const readLInk = Color(0xFF341E06); // verse, buttons, numbers
  static const readLTitle = Color(0xFFA17550); // copper title
  static const readLCopper = Color(0xFFC99561); // arch, divider, badge line
  static const readLBook = Color(0xFFC1864E);
  static const readLCrescent = Color(0xFFE2B278);
  static const readLMosque = Color(0xFFDEC5A7);
  static const readLLattice = Color(0xFFE4C7A5);
  static const readLPillFill = Color(0xFFE3CFBB);
  static const readLPillRim = Color(0xFFD8BDA4);
  static const readLDiscFill = Color(0xFFEADCCB);
  static const readLDiscRim = Color(0xFFDFC9B3);
  static const readLADisc = Color(0xFFF2E6D8);
  static const readLDotOff = Color(0xFFE9D6C0);
  static const readLDotDone = Color(0xFFD9BC9C);
  static const readLDotOn = Color(0xFF9B6E48);
  static const readLBadgeFill = Color(0xFFFCF4E8);
  // Screen 02 bar in the light reading lesson (capsule, pause button).
  static const lessonLCapsule = Color(0xFFDBD8CB);
  static const lessonLCapsuleRim = Color(0xFFE9E4D7);
  static const lessonLButton = Color(0xFFFBF2E4);
  static const lessonLRing = Color(0xFFEAB87C);
  static const lessonLInk = Color(0xFF341900);

  // Screen 10, test lesson: sampled on screens/10-test-lesson/reference.webp
  // and reference-answer.webp (conflicts T1–T6 in STYLE-CONFLICTS.md).
  static const testTitleTop = Color(0xFFFBDD72); // gold title (T1)
  static const testTitleBottom = Color(0xFFF0BE34);
  static const testSubtitle = Color(0xFFC8DDC6);
  static const testCardTop = Color(0xFF033428); // card, darker than 08 (T3)
  static const testCardMid = Color(0xFF012B21);
  static const testCardBottom = Color(0xFF00251E);
  static const testNavFill = Color(0xFF104430); // question circles
  static const testNavRim = Color(0xFF5C8F6F);
  static const testNavText = Color(0xFFD5E4D2);
  static const testNavOnTop = Color(0xFFF4C842); // current circle (gold)
  static const testNavOnBottom = Color(0xFFDDA00A);
  static const testRowFill = Color(0xFF0B3A2A); // option rows (T2)
  static const testRowRimTop = Color(0xFF70A685);
  static const testRowRimBottom = Color(0xFF498163);
  static const testRadio = Color(0xFFBBD7BD);
  static const testSelTop = Color(0xFF214E2D); // selected row (10b)
  static const testSelBottom = Color(0xFF1A4728);
  static const testSelRim = Color(0xFFFCE680);
  static const testSelDot = Color(0xFFFDCE2D);
  static const testPillTop = Color(0xFF2B481C); // «+10 نقطة», confirm button
  static const testPillBottom = Color(0xFF00211A);
  static const testPillRimTop = Color(0xFFF7EE9E);
  static const testPillRimBottom = Color(0xFFFFD229);
  static const testPillText = Color(0xFFF9EAAC);
  // Feedback (owner's choice A, mockup feedback-a-*): jewel green / red (T5).
  static const testOkTop = Color(0xFF1F6A45);
  static const testOkBottom = Color(0xFF10503A);
  static const testOkRim = Color(0xFF56C98C);
  static const testOkDiscTop = Color(0xFF6EDDA0);
  static const testOkDisc = Color(0xFF2A9A5E);
  static const testOkText = Color(0xFF9BE8BE);
  static const testKoTop = Color(0xFF5A2A22);
  static const testKoBottom = Color(0xFF43201B);
  static const testKoRim = Color(0xFFD0644F);
  static const testKoDiscTop = Color(0xFFF08A72);
  static const testKoDisc = Color(0xFFB4453A);
  // Partly correct answer (owner, 2026-11-26): jewel amber.
  static const testPartTop = Color(0xFF5A4A1A);
  static const testPartBottom = Color(0xFF40351A);
  static const testPartRim = Color(0xFFE2B243);
  static const testPartDiscTop = Color(0xFFF7D47A);
  static const testPartDisc = Color(0xFFC98E1E);
  static const testLPartTop = Color(0xFFFBEFD0);
  static const testLPartBottom = Color(0xFFF4E0AE);
  static const testLPartRim = Color(0xFFC9962E);
  // Screen 30, onboarding decor (sampled on reference-b-level-dark, 2026-11-28):
  // big arc gold, dark mosque silhouette and the green glow behind it.
  static const onbArc = Color(0xFFC99300);
  // Sampled on screens/30-onboarding/reference-*-{dark,light}.webp (owner
  // 2026-11-28: «as the reference, unless the app already has a standard»).
  static const onbCardTop = Color(0xFF115328); // card A fill
  static const onbCardMid = Color(0xFF003A26);
  static const onbCardBottom = Color(0xFF003322);
  static const onbFieldFill = Color(0xFF003A24);
  static const onbFieldRim = Color(0xFFA7C78E); // #B8D498 core, #93B275 edge
  static const onbSepLight = Color(0xFF559677);
  static const onbSepDark = Color(0xFF1E593F);
  static const onbAvatarRim = Color(0xFF9EBD89);
  static const onbRingTop = Color(0xFFFFE877); // chosen avatar
  static const onbRingBottom = Color(0xFFCAA73E);
  static const onbOptTop = Color(0xFF0D562D); // level / goal card, idle
  static const onbOptMid = Color(0xFF023F26);
  static const onbOptBottom = Color(0xFF013624);
  static const onbOptRim = Color(0xFF8C9B5B);
  static const onbSelTop = Color(0xFF105529); // selected card
  static const onbSelMid = Color(0xFF043C25);
  static const onbSelBottom = Color(0xFF013622);
  static const onbSelRim = Color(0xFFD9B23A); // #BE992A … #FFF8A4
  static const onbSelCore = Color(0xFFFFF8A4);
  static const onbSelGlow = Color(0xFFE8C040);
  static const onbCheckFill = Color(0xFF3F4A10);
  static const onbCheckRim = Color(0xFFFFE05B);
  static const onbCheckInk = Color(0xFFFFF9CC);
  static const onbDotOn = Color(0xFFF6B62C);
  static const onbDotOff = Color(0xFF276643);
  static const onbLFieldFill = Color(0xFFFDF2EA);
  static const onbLFieldRim = Color(0xFFE6D2C4);
  static const onbLSep = Color(0xFFE5D6C2);
  static const onbLAvatarRim = Color(0xFFE9D8C5);
  static const onbLRing = Color(0xFFF7DAA0);
  static const onbLOptTop = Color(0xFFFEF7EC);
  static const onbLOptBottom = Color(0xFFFDF2E3);
  static const onbLOptRim = Color(0xFFE4CAAA);
  static const onbLSelFill = Color(0xFFFEF0D3);
  static const onbLSelRim = Color(0xFFE5AA36); // #EBB248 / #DFA124
  static const onbLSelGlow = Color(0xFFFFD98A);
  static const onbLCheckFill = Color(0xFFCD8C12);
  static const onbLCheckRim = Color(0xFFDEA42B);
  static const onbLDotOn = Color(0xFFD39111);
  static const onbLDotOff = Color(0xFFF0DDC3);
  static const onbLLattice = Color(0xFFE2B970);
  static const onbLArc = Color(0xFFC99761); // light big arc
  // Texts as the reference (owner 2026-11-28; STYLE-CONFLICTS O2).
  static const onbTitle = Color(0xFFF1E7C6);
  static const onbInk = Color(0xFFEEEBC8);
  static const onbHint = Color(0xFF9BBA8F);
  static const onbLTitle = Color(0xFF643E12);
  static const onbLInk = Color(0xFF5C3B13);
  static const onbLHint = Color(0xFFAC8C67);
  static const onbFlame = Color(0xFFF5CF5A); // flame (O3)
  static const onbLFlame = Color(0xFFD9962A);
  static const onbFlameHalo = Color(0xFFE08A1E);
  static const onbSelOuter = Color(
    0xFF9E8222,
  ); // selected rim, outer band #BE9929 → #7E6E12
  static const onbInnerGlow = Color(
    0xFF7A8A22,
  ); // warm olive glow inside the selected card
  static const onbTealTop = Color(0xFF03412E); // goal card (C), idle
  static const onbTealMid = Color(0xFF013626);
  static const onbTealBottom = Color(0xFF023E2C);
  static const onbTealRim = Color(0xFF3A7C61);
  static const onbMosque = Color(0xFF02331F);
  static const onbMosqueGlow = Color(0xFF1F9A62);
  // Light theme of the test (from the 08 light tokens).
  static const testLRowFill = Color(0xFFF7EEE1);
  static const testLRowRim = Color(0xFFDCC5AC);
  static const testLRadio = Color(0xFFB99572);
  static const testLSelTop = Color(0xFFF8E7C4);
  static const testLSelBottom = Color(0xFFF3DDB2);
  static const testLSelRim = Color(0xFFD9A441);
  static const testLNavFill = Color(0xFFF6EDE0);
  static const testLOkTop = Color(0xFFDDF1E2);
  static const testLOkBottom = Color(0xFFCDEAD5);
  static const testLOkRim = Color(0xFF3E9B66);
  static const testLKoTop = Color(0xFFF7E0DA);
  static const testLKoBottom = Color(0xFFF1D0C8);
  static const testLKoRim = Color(0xFFC0503E);
  // Light buttons filled, white text (owner, 2026-11-26).
  static const testLGoldTop = Color(0xFFE6BB58);
  static const testLGoldBottom = Color(0xFFC48F2C);
  static const testLGoldRimTop = Color(0xFFF6DC98);
  static const testLGoldRimBottom = Color(0xFFAE7A22);
  static const testLGreenTop = Color(0xFF4FA676);
  static const testLGreenBottom = Color(0xFF2E7A52);
  static const testLGreenRimTop = Color(0xFF8DD2AA);
  static const testLRedTop = Color(0xFFC95A47); // «إعادة الاختبار» when failed
  static const testLRedBottom = Color(0xFF9C3527);
  static const testLRedRimTop = Color(0xFFEE9C8A);
  // Score colour of the results ring (owner, 2026-11-26).
  static const testScoreRedLow = Color(0xFFB8402F);
  static const testScoreRed = Color(0xFFD9583A);
  static const testScoreAmber = Color(0xFFD98A24); // 51%: dark amber
  static const testScoreAmberHigh = Color(0xFFDDA02A);
  static const testScoreGold = Color(0xFFE9B83A); // pass mark
  // Screen 22, listening lesson: values measured on `22-lezione-ascolto.webp`
  // (conflicts L1–L4 in `STYLE-CONFLICTS.md`).
  static const listenWord = Color(0xFFE2B92B); // asked / recited word
  // Light theme: the recited word's own colour (owner, 2026-12-02).
  static const listenLitLight = Color(0xFFD98A00);
  static const listenWavePlayed = Color(0xFFEAB00B);
  static const listenWaveRest = Color(0xFF3B6C39);
  static const listenLine = Color(0xFF2F6352); // line above the bottom row
  static const listenPillFill = Color(0xFF032F21);
  static const listenPillRim = Color(0xFFC9D39A); // pale gold-cream, 0.25u
  static const listenGoldTop = Color(0xFFF3BF41); // selected answer
  static const listenGoldBottom = Color(0xFFE49F17);
  static const listenGoldRim = Color(0xFFFEE987);
  static const testScoreFull = Color(0xFFFFDC5E); // 100%: full bright gold
  static const testLScoreRed = Color(0xFFB9452F);
  static const testLScoreAmber = Color(0xFFC27A1C);
  static const testLScoreGold = Color(0xFFC9962E);
  static const testLScoreFull = Color(0xFFD9A21E);
  // Screen 12, daily challenges (sampled on the reference, 2026-11-25).
  static const chalRim = Color(0xFFFBC411); // tile rim core
  static const chalRimLight = Color(0xFFFFE98A); // open tile rim highlight
  static const chalTileTop = Color(0xFF052A17);
  static const chalTileBottom = Color(0xFF01200F);
  static const chalOpenTop = Color(0xFF2A3A10); // olive glass of the open tile
  static const chalOpenBottom = Color(0xFF1A2C0B);
  static const chalPillTop = Color(0xFF0E4422);
  static const chalPillBottom = Color(0xFF0B3519);
  static const chalPillRim = Color(0xFFB9A52E);
  static const chalOpenPill = Color(0xFF4A4D0E);
  static const chalLine = Color(0xFFFFE451); // connector core
  static const chalLineTrack = Color(0xFF2C4A25); // connector not yet lit
  static const chalCapsuleTop = Color(0xFF062C18);
  static const chalCapsuleBottom = Color(0xFF022412);
  static const chalCapsuleRim = Color(0xFFFFFE64); // rim core, top
  static const chalCapsuleRimLow = Color(0xFFFAC102); // rim core, bottom
  static const chalCapsuleRimOuter = Color(0xFFFFB201);
  static const chalLineEdge = Color(0xFFFEFCD6); // pale top edge of the line
  static const chalOpenRimTop = Color(0xFFEBC952);
  static const chalOpenRimBottom = Color(0xFFB47F01);
  static const chalOpenRimCore = Color(0xFFFDFBD1);
  static const chalOpenRimInner = Color(0xFFE9DD97);
  static const chalDisc = Color(0xFF3A3C08);
  static const chalDiscEdge = Color(0xFF242E06);
  static const chalDiscRim = Color(0xFFF5CC02);
  static const chalText = Color(0xFFF7F1DC); // «50», streak number
  static const chalLabel = Color(0xFFE1E1C1); // subtitle, streak label
  static const chalBandEdge = Color(0xFFB8932E); // gold edge of the bottom band

  // Screen 29, profile: reference values (`reference-dark.webp`,
  // `reference-light.webp`), conflicts P1–P6 in STYLE-CONFLICTS.md.
  static const profCardTop = Color(0xFF013121);
  static const profCardBottom = Color(0xFF033420);
  static const profCardRim = Color(0xFFF6F3B8); // pale gold core
  static const profCardGlow = Color(0x80E3C94E);
  static const profPanelFill = Color(0xFF012F1F);
  static const profPanelRim = Color(0xFF579177);
  static const profTileTop = Color(0xFF013322);
  static const profTileBottom = Color(0xFF013220);
  static const profLevelRim = Color(0xFFB3E1B6);
  static const profPillRim = Color(0xFFE8D255);
  static const profPillText = Color(0xFFF1D143);
  static const profGlyph = Color(0xFFF2CD5D);
  static const profCity = Color(0xFFDCE3CF);
  static const profDivider = Color(0xFFEDE27A);
  static const profHeaderDivider = Color(0xFFE6D25E);
  static const profVDivider = Color(0xFFD6E6C2);
  static const profAvatarLattice = Color(0xFF5F8248);
  static const profLattice = Color(0x8C5E7A34); // faint olive lines
  static const profRingTop = Color(0xFFF9EFA0);
  static const profRingBottom = Color(0xFFF2DE7C);
  static const profRingLine = Color(0xFFB69818); // darker line inside the ring
  static const profRingGlow = Color(0xFFF2C94C);
  static const profArchGlow = Color(0x99F5D25A);
  static const profFloorGlow = Color(0xFFD9C93A); // light under the Quran stand
  // Light theme.
  static const profLBg = Color(0xFFFEF3E8);
  static const profLInk = Color(0xFF643913);
  static const profLCity = Color(0xFF7A5634);
  static const profLCardTop = Color(0xFFFEF2E6);
  static const profLCardBottom = Color(0xFFFFF6E7);
  static const profLCardRim = Color(0xFFBA8642);
  static const profLCardRimSide = Color(0xFFD59E5E);
  static const profLCardGlow = Color(0x33D59E5E);
  static const profLPanelFill = Color(0xFFFDF2E3);
  static const profLPanelRim = Color(0xFFEBD6BE);
  static const profLTileRim = Color(0xFFC9B193);
  static const profLLevelRim = Color(0xFFAA7534);
  static const profLPill = Color(0xFF114223);
  static const profLGlyph = Color(0xFFE8A302);
  static const profLBook = Color(0xFF91570D);
  static const profLMedal = Color(0xFFD9940A);
  static const profLDivider = Color(0xFFBE8E33);
  static const profLLattice = Color(0xFFEBD8C0);
  static const profLArch = Color(0xFFCFAD82);
  static const profLMosque = Color(0xFFE0C2A3);
  static const profLHeaderBook = Color(0xFFAF751C);
  // Screen 31, daily practice (owner, 2026-11-28: «as the reference»; sampled on
  // `screens/31-daily-practice/reference-*.webp`, STYLE-CONFLICTS P31-n).
  static const pracTitle = Color(0xFFEFE7C5); // header title, cream
  static const pracInk = Color(0xFFECE6C6); // card / panel texts
  static const pracSub = Color(0xFFE7E6C5);
  static const pracPanelTop = Color(0xFF023F28);
  static const pracPanelMid = Color(0xFF01331F);
  static const pracPanelBottom = Color(0xFF00291B);
  static const pracPanelRimTop = Color(0xFF70B892);
  static const pracPanelRimSide = Color(0xFF4D8A6C);
  static const pracPanelRimBottom = Color(0xFF63B580);
  static const pracTileTop = Color(0xFF0B4F34);
  static const pracTileMid = Color(0xFF023926);
  static const pracTileBottom = Color(0xFF023D29);
  static const pracTileRimTop = Color(0xFF73B991);
  static const pracTileRimSide = Color(0xFF4C966F);
  static const pracBand = Color(
    0xFF1F5A3D,
  ); // ogee band (03 `cardPattern`, dimmer: critic v1)
  static const pracDoneTop = Color(0xFFE9BD3C);
  static const pracDoneMid = Color(0xFFAA8106);
  static const pracDoneBottom = Color(0xFF846401);
  static const pracDoneInk = Color(0xFFFFF4C0);
  static const pracTodayRim = Color(0xFFF2D44C);
  static const pracTodayInk = Color(0xFFE6EBCB);
  static const pracDayTop = Color(0xFF0C442C);
  static const pracDayBottom = Color(0xFF053621);
  static const pracDayRim = Color(0xFF2F6A4F);
  static const pracDayInk = Color(0xFFC9D4BA);
  static const pracSeparator = Color(0xFF8EA667);
  static const pracVeil = Color(0xC2001A0C); // ≈ 76 % over the lesson, no blur
  static const pracLaterFill = Color(0xFF013720);
  static const pracLaterRim = Color(0xFF3B7E5A);
  static const pracCalendar = Color(0xFFF2B42A);
  static const pracCalendarPage = Color(0xFF6A4A08);
  // Light theme.
  static const pracLTitle = Color(0xFF603A17);
  static const pracLInk = Color(0xFF5E3C1B);
  static const pracLPanel = Color(0xFFFEF6EE);
  static const pracLPanelRim = Color(0xFFE1C7B0);
  static const pracLTileTop = Color(0xFFFDF8EE);
  static const pracLTileBottom = Color(0xFFFFF5E9);
  static const pracLTileRim = Color(0xFFE3C9B2);
  static const pracLBand = Color(0xFFEFDCC2);
  static const pracLDoneTop = Color(0xFFFFC74C);
  static const pracLDoneMid = Color(0xFFEFAA1F);
  static const pracLDoneBottom = Color(0xFFCB870A);
  static const pracLTodayRim = Color(0xFFF3D08E);
  static const pracLDay = Color(0xFFF4E3D1);
  static const pracLDayInk = Color(0xFF6E5536);
  static const pracLSeparator = Color(0xFFEDC377);
  static const pracLVeil = Color(0x4D9C7350); // ≈ 30 % warm veil (critic v1)
  static const pracLLaterFill = Color(0xFFFDF0DE);
  static const pracLLaterRim = Color(0xFFEECA9D);
  static const pracLLaterInk = Color(0xFF4E3012);
  static const pracLCalendarPage = Color(0xFFFCE6B4);
  static const pracLMosque = Color(0xFFE6C8A5); // light mosque, sampled
  // Tile glyphs, one colour for the three (owner 2026-11-28: the headphones as
  // the other icons), and the flame's gradient, sampled on the references.
  static const pracGlyph = Color(0xFFEEE8C7);
  static const pracLGlyph = Color(0xFF5E3A17);
  static const pracFlame = [
    Color(0xFFF8D05D),
    Color(0xFFFCCA4F),
    Color(0xFFF0BE45),
  ];
  static const pracLFlame = [
    Color(0xFFFDC540),
    Color(0xFFF6B62D),
    Color(0xFFE6A11A),
    Color(0xFFC2800C),
  ];
  static const pracLFlameInner = Color(0xFFFCE3A0);
}

/// Titles (screen title, card titles): warm cream with a soft drop shadow,
/// as the ChatGPT titles (owner, 2026-11-21). The screen title adds a
/// top-to-bottom cream gradient (titleTop → titleBottom).
const titleCream = Color(0xFFFAF1D8);
const titleTop = Color(0xFFFFFBEA);
const titleBottom = Color(0xFFE9D7A8);
List<Shadow> titleShadows(double u) => [
  Shadow(
    color: Colors.black.withValues(alpha: 0.45),
    offset: Offset(0, u * 0.3),
    blurRadius: u * 0.6,
  ),
];

/// Shadow of the side rail / open menu on the content (owner, 2026-11-21):
/// the navigation reads as a layer above the screen.
List<BoxShadow> railShadows(double u) => [
  BoxShadow(
    color: Colors.black.withValues(alpha: 0.45),
    blurRadius: u * 3.2,
    offset: Offset(-u * 0.9, 0),
  ),
  BoxShadow(
    color: Colors.black.withValues(alpha: 0.30),
    blurRadius: u * 0.8,
    offset: Offset(-u * 0.25, 0),
  ),
];

/// Text in Readex Pro (variable font): the closest match to the ChatGPT titles.
TextStyle readex(
  double size, {
  double weight = 500,
  Color color = RateelColors.cream,
}) {
  return TextStyle(
    fontFamily: 'ReadexPro',
    fontSize: size,
    color: color,
    height: 1.25,
    fontVariations: [FontVariation('wght', weight)],
  );
}

/// Cairo (variable, wght 200–1000): screen 14 lettering, chosen by the owner
/// as the closest to its reference (2026-11-25). Style conflict S4.
TextStyle cairo(
  double size, {
  double weight = 500,
  Color color = RateelColors.cream,
}) {
  return TextStyle(
    fontFamily: 'Cairo',
    fontSize: size,
    color: color,
    height: 1.25,
    fontVariations: [FontVariation('wght', weight)],
  );
}

/// Review aid of the light-theme variants (owner's comparisons, 2026-11-29):
/// `?<key>=<value>` in the web build; on the phone the default applies.
String reviewParam(String key, String fallback) =>
    reviewParams[key] ?? fallback;

/// Theme of the whole app (LIGHT-THEME.md, 2026-11-29): follows
/// `AppSettings.light` (settings 23, onboarding 30, the lessons' moon).
final themeMode = ValueNotifier<ThemeMode>(ThemeMode.dark);

/// Position of the app between the dark (0) and the light (1) theme, carried by
/// the [ThemeData] so that `MaterialApp`'s theme animation lerps it: every
/// screen reads it with [appPal] and mixes its dark and light tokens.
class RateelThemeT extends ThemeExtension<RateelThemeT> {
  const RateelThemeT(this.t);

  final double t;

  @override
  RateelThemeT copyWith({double? t}) => RateelThemeT(t ?? this.t);

  @override
  RateelThemeT lerp(covariant RateelThemeT? other, double x) =>
      RateelThemeT(t + ((other?.t ?? t) - t) * x);
}

/// Colours of the two themes for the app screens; [t] 0 = dark, 1 = light
/// (same API as the lessons' `LessonPal`).
class AppPal {
  const AppPal(this.t);

  final double t;

  bool get light => t > 0.5;
  Color c(Color dark, Color light) => Color.lerp(dark, light, t)!;
  double d(double dark, double light) => dark + (light - dark) * t;
}

/// The app's theme position at [context] (rebuilds when the theme changes).
AppPal appPal(BuildContext context) =>
    AppPal(Theme.of(context).extension<RateelThemeT>()?.t ?? 0);

ThemeData rateelDarkTheme() => ThemeData(
  brightness: Brightness.dark,
  fontFamily: 'ReadexPro',
  scaffoldBackgroundColor: RateelColors.bgBottom,
  colorScheme: const ColorScheme.dark(
    primary: RateelColors.gold,
    surface: RateelColors.bgBottom,
  ),
  extensions: const [RateelThemeT(0)],
);

/// Light theme: base = the 08 light family (LIGHT-THEME.md Q1, suggestion).
ThemeData rateelLightTheme() => ThemeData(
  brightness: Brightness.light,
  fontFamily: 'ReadexPro',
  scaffoldBackgroundColor: RateelLight.bgEdge,
  colorScheme: const ColorScheme.light(
    primary: RateelLight.gold,
    surface: RateelLight.bgEdge,
    onSurface: RateelLight.ink,
  ),
  extensions: const [RateelThemeT(1)],
);

/// Shared light tokens of the whole app (LIGHT-THEME.md; table in
/// DESIGN-SYSTEM.md «Light»). Base: the 08 family (`readL*`, approved R6);
/// side rail sampled on the light rails of `29-profile/reference-light.webp`
/// and `11-leaderboard/redesign-2026-11-28-light.webp` (they agree).
class RateelLight {
  RateelLight._();

  // Content (08 family).
  static const bgCentre = RateelColors.readLBgCentre; // #F9F1E3
  static const bgEdge = RateelColors.readLBgEdge; // #FBF2E5
  static const cardTop = RateelColors.readLCardTop;
  static const cardMid = RateelColors.readLCardMid;
  static const cardBottom = RateelColors.readLCardBottom;
  static const cardRim = RateelColors.readLCardRim; // #E6D6C2
  static const cardRimSide = RateelColors.readLCardRimSide; // #CBAC93
  static const ink = RateelColors.readLInk; // #341E06
  static const inkSoft = Color(0xFF5E3C1B); // descriptions (= 31 `pracLInk`)
  static const pillFill = RateelColors.readLBadgeFill; // #FCF4E8
  static const discBottom = RateelColors.readLToolFill; // #F6EDE0, disc base
  static const ringEdge = Color(0xFFB08A4A); // hairlines of the gold rings
  // Gold rim on cream (= 13 light `achLRim*`).
  static const rimGoldEdge = Color(0xFFC9A35A);
  static const rimGoldCore = Color(0xFFEBC56A);
  static const rimGoldLight = Color(0xFFFFF1CC);
  static const doneInk = Color(
    0xFF2F9A4A,
  ); // «earned» green on cream (13 light)
  // Brighter golds of the light references (critic v1-a: the dark golds with
  // green text look dull on cream): discs, bubbles, pills, active tabs.
  static const goldBrightTop = Color(0xFFFFD45A);
  static const goldBrightBottom = Color(0xFFF7B414);
  static const goldTab5 = [
    Color(0xFFFFE27A),
    Color(0xFFFED558),
    Color(0xFFFED04A),
    Color(0xFFFFCB2D),
    Color(0xFFFFE58A),
  ];
  static const goldBright3 = [
    Color(0xFFFFE47C),
    Color(0xFFFED85A),
    Color(0xFFFED43C),
  ];
  static const title = RateelColors.readLTitle; // copper #A17550
  static const titleDeep = Color(0xFF8A5F3C); // bottom of big title gradients
  // Screen titles in dark brown, as 29 / 31 (owner 2026-11-29, Q «titles»).
  static const titleInk = Color(0xFF603A17);
  static const titleInkDeep = Color(0xFF4B2A0C);

  /// Title gradient: flat (default) or `?lightTitle=grad` (owner comparing).
  static List<Color> get titleGrad =>
      reviewParam('lightTitle', 'flat') == 'grad'
      ? const [Color(0xFF7A4E24), titleInkDeep]
      : const [titleInk, titleInk];

  /// Dividers: copper (default) or `?lightDivider=gold` (owner comparing).
  static bool get goldDividers =>
      reviewParam('lightDivider', 'copper') == 'gold';

  /// Panel rims: gold (today) or `?lightRim=tan` (owner comparing).
  static bool get tanRims => reviewParam('lightRim', 'gold') == 'tan';
  static const copper = RateelColors.readLCopper; // #C99561
  static const mosque = RateelColors.readLMosque;
  static const lattice = RateelColors.readLLattice;
  static const gold = Color(0xFFD9A441); // deeper gold that reads on cream
  static const goldDeep = Color(
    0xFFAE7A22,
  ); // gold text / glyphs on cream (≥ 3:1)
  static const lockedInk = Color(
    0xFF6F5A45,
  ); // titles of locked units / lessons
  static const track = RateelColors.readLDotOff; // unlit path / progress track
  /// Title divider gradient (7 stops, as the dark `divider*` ones): copper,
  /// or gold with `?lightDivider=gold`.
  static List<Color> get dividerStops =>
      goldDividers ? _dividerGold : _dividerCopper;
  static const _dividerGold = [
    Color(0x00D8A028),
    Color(0xFFC9922A),
    Color(0xFFD8A028),
    Color(0xFFE3B03A),
    Color(0xFFD8A028),
    Color(0xFFC9922A),
    Color(0x00D8A028),
  ];
  static const _dividerCopper = [
    Color(0x00C99561),
    copper,
    title,
    title,
    title,
    copper,
    Color(0x00C99561),
  ];
  // Side rail and open menu.
  static const railPanel = Color(0xFFFEF4E8);
  static const railEdge = Color(0xFFC19C78); // thin line on the content side
  static const railTileFill = Color(0xFFFFF7EC);
  static const railTileRim = Color(0xFFE7D2BC);
  static const railIcon = Color(0xFF5A3210); // brown icons
  static const railActiveCentre = Color(0xFFFEDE8C); // pale gold disc
  static const railActiveEdge = Color(0xFFF6C962);
  // Selected tile of 27 / certificates (owner r10): copper rim, amber halo.
  static const selRimEdge = Color(0xFF7A4A1C);
  static const selRimCore = Color(0xFFB8732E);
  static const selRimLight = Color(0xFFF2C17A);
  static const selHalo = Color(0xFFD08A2E);
  static const selInner = Color(0xFFF3CF94);
  // Owner r11 «troppo forte»: lighter copper for the default thin rim.
  static const selSoftEdge = Color(0xFFA9773F);
  static const selSoftCore = Color(0xFFCB9353);
  static const railActiveRim = Color(0xFFEDC241);
  static const railRowFill = Color(0xFFFBE7B5); // selected row, open menu
  static const railRowRim = Color(0xFFD9A441);
  static const railDivider = Color(0xFFDCC7B0); // = readLSeparator
  static const railShade = Color(0xFF8A5A22); // warm shadow / dimming colour
}

/// Shadow of the side rail on the content, by theme: black in dark (owner,
/// 2026-11-21), soft warm brown in light (LT7).
List<BoxShadow> railShadowsFor(double u, double t) => [
  BoxShadow(
    color: Color.lerp(
      Colors.black.withValues(alpha: 0.45),
      RateelLight.railShade.withValues(alpha: 0.14),
      t,
    )!,
    blurRadius: u * 3.2,
    offset: Offset(-u * 0.9, 0),
  ),
  BoxShadow(
    color: Color.lerp(
      Colors.black.withValues(alpha: 0.30),
      RateelLight.railShade.withValues(alpha: 0.10),
      t,
    )!,
    blurRadius: u * 0.8,
    offset: Offset(-u * 0.25, 0),
  ),
];
