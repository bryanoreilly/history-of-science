# Rendering and device compatibility

Keep model engine independent of UI renderer. Provide accessible text+table first, static diagram, optional lightweight interactive 2D, animation and advanced 3D only if supported. Do not block reading, navigation, or audio when an optional model fails. Avoid automatic expensive downloads, use lazy-load and reduced motion, keyboard/touch controls, screen-reader labels and readable mobile layout. Test desktop, iOS and Android, including the reported Android audio issue. No new hardware-specific or cloud runtime dependency without review.
