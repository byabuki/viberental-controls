import { Image, Pressable, StyleSheet, Text, View } from "react-native";
import { useAppContext } from "../context/AppContext";

const BADGES = {
  "iron-meridian":    require("../assets/featured-content/badges/iron-meridian.png"),
  "hollow-crown":     require("../assets/featured-content/badges/hollow-crown.png"),
  "ember-falls":      require("../assets/featured-content/badges/ember-falls.png"),
  "skybound":         require("../assets/featured-content/badges/skybound.png"),
  "fracture-point":   require("../assets/featured-content/badges/fracture-point.png"),
  "last-cartographer":require("../assets/featured-content/badges/last-cartographer.png"),
  "void-protocol":    require("../assets/featured-content/badges/void-protocol.png"),
  "starfall-drift":   require("../assets/featured-content/badges/starfall-drift.png"),
  "crimson-harvest":  require("../assets/featured-content/badges/crimson-harvest.png"),
  "neon-cascade":     require("../assets/featured-content/badges/neon-cascade.png"),
};

function slugFromBadge(badge) {
  return badge.split("/").pop().replace(".png", "");
}

export default function ContentTile({ content }) {
  const { setFocusedContent } = useAppContext();
  const slug = slugFromBadge(content.badge);

  return (
    <View style={styles.container}>
      <Pressable onHoverIn={() => setFocusedContent(content.title)}>
        <Image source={BADGES[slug]} style={styles.badge} />
      </Pressable>
      <Text style={styles.title} numberOfLines={1}>{content.title}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    alignItems: "center",
    gap: 12,
    width: 120,
  },
  badge: {
    width: 120,
    height: 120,
    borderRadius: 16,
  },
  title: {
    fontSize: 13,
    fontWeight: "600",
    color: "#fff",
    textAlign: "center",
  },
});
