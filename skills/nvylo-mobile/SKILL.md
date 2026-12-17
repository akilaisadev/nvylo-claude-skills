---
name: nvylo-mobile
description: >-
  Mobile engineering for Expo, React Native, Flutter, iOS/Android native UI,
  60fps bridge/rendering performance, simulator testing, and App Store / Google
  Play release readiness. Use when building, profiling, or shipping mobile apps.
---

# NVYLO Mobile Engineering

Deliver native-feeling, offline-resilient, 60/120fps mobile apps that pass App Store and Play Store review on the first submission.

## Architecture & Native UI

- **Expo / React Native**: Use Expo Router file-based navigation, native platform primitives (sheets, tabs, haptics, SafeAreaView), and `FlashList` / virtualized lists for large datasets—never `ScrollView` + `.map()` over unbounded lists.
- **Flutter**: Keep `build()` methods pure and shallow, hoist `const` widgets, dispose controllers/streams, and use `ListView.builder` / `SliverList`.
- **Offline & Network Resilience**: Cache critical reads, show clear offline/stale indicators, handle token refresh races with a single mutex/inflight promise, and deduplicate retry mutations.

## Performance & Verification

- Keep JS/UI threads unblocked: move heavy animations to Reanimated/worklets (`useNativeDriver: true`), avoid inline closures/style allocations in hot list items, and size/cache images (`expo-image` / `cached_network_image`).
- Test on real simulators/emulators (iOS Simulator / Android Emulator) covering cold start, deep links, background/foreground resume, keyboard avoidance, and small-screen + dynamic font scaling.

## Store Release Gate

- **iOS**: Verify `PrivacyInfo.xcprivacy` (Privacy Manifest), required reason APIs, App Tracking Transparency (if applicable), icons/launch screens, and `ITSAppUsesNonExemptEncryption`.
- **Android**: Verify Play `targetSdkVersion` compliance, signed release AAB (never commit `.jks` or keystore passwords), ProGuard/R8 rules, and crash/ANR thresholds before 100% rollout.
