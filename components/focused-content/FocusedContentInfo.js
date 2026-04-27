import { StyleSheet, View } from "react-native";
import FocusedContentTagline from "./FocusedContentTagline";
import FocusedContentTitle from "./FocusedContentTitle";

export default function FocusedContentInfo() {
  return (
    <View style={styles.container}>
      <FocusedContentTitle />
      <FocusedContentTagline />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    gap: 8,
    padding: 24,
  },
});
