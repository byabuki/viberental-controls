import { useEffect, useRef, useState } from "react";
import { Animated, StyleSheet, View } from "react-native";
import { useAppContext } from "../../context/AppContext";
import content from "../../assets/featured-content/content.json";
import contentPreviews from "../../assets/featured-content/contentPreviews";

function slugFromPreview(preview) {
  return preview.split("/").pop().replace(".png", "");
}

function sourceForTitle(title) {
  const item = content.find((c) => c.title === title);
  if (!item) return null;
  return contentPreviews[slugFromPreview(item.preview)];
}

export default function FocusedContentPreview() {
  const { focusedContent } = useAppContext();

  const [currentSource, setCurrentSource] = useState(() => sourceForTitle(focusedContent));
  const [nextSource, setNextSource] = useState(null);
  const fadeAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    const incoming = sourceForTitle(focusedContent);
    if (!incoming || incoming === currentSource) return;

    setNextSource(incoming);
    fadeAnim.setValue(0);

    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 1000,
      useNativeDriver: true,
    }).start(() => {
      setCurrentSource(incoming);
      setNextSource(null);
      fadeAnim.setValue(0);
    });
  }, [focusedContent]);

  return (
    <View style={styles.container}>
      {currentSource && (
        <Animated.Image source={currentSource} style={styles.image} />
      )}
      {nextSource && (
        <Animated.Image
          source={nextSource}
          style={[styles.image, styles.next, { opacity: fadeAnim }]}
        />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    width: "100%",
    height: "100%",
  },
  image: {
    width: "100%",
    height: "100%",
    resizeMode: "cover",
  },
  next: {
    position: "absolute",
    top: 0,
    left: 0,
  },
});
