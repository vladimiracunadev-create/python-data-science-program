import React from "react";
import { Image, StyleSheet, View } from "react-native";

import { LESSON_IMAGES } from "../data/lessonImages";

export default function LessonImage({ source, alt }) {
  const asset = LESSON_IMAGES[String(source).replace("lesson://", "")];
  if (!asset) {
    return null;
  }
  const { width, height } = Image.resolveAssetSource(asset);
  return (
    <View style={styles.frame}>
      <Image
        source={asset}
        accessibilityLabel={alt}
        style={{ width: "100%", height: undefined, aspectRatio: width / height }}
        resizeMode="contain"
      />
    </View>
  );
}

const styles = StyleSheet.create({
  frame: { width: "100%", backgroundColor: "#ffffff", borderRadius: 8, padding: 4, marginVertical: 8 },
});
