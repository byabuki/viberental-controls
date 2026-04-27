import { useEffect } from "react";
import { StyleSheet, View } from "react-native";
import { StatusBar } from "expo-status-bar";
import AppTileRow from "../components/AppTileRow";
import ContentTileRow from "../components/ContentTileRow";
import FocusedContentDescription from "../components/focused-content/FocusedContentDescription";
import FocusedContentInfo from "../components/focused-content/FocusedContentInfo";
import FocusedContentPreview from "../components/focused-content/FocusedContentPreview";
import SettingsTile from "../components/SettingsTile";
import { AppProvider, useAppContext } from "../context/AppContext";
import apps from "../assets/streaming-apps/apps.json";
import content from "../assets/featured-content/content.json";

function HomeScreenContent() {
  const { setFocusedContent } = useAppContext();

  useEffect(() => {
    setFocusedContent(content[0].title);
  }, []);

  return (
    <View style={styles.container}>
      <StatusBar style="auto" />
      <View style={styles.preview}>
        <FocusedContentPreview />
      </View>
      <View style={styles.titleOverlay}>
        <FocusedContentInfo />
      </View>
      <View style={styles.bottom}>
        <FocusedContentDescription />
        <ContentTileRow />
        <AppTileRow apps={apps} />
      </View>
      <View style={styles.settingsTile}>
        <SettingsTile />
      </View>
    </View>
  );
}

export default function HomeScreen() {
  return (
    <AppProvider>
      <HomeScreenContent />
    </AppProvider>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#1a1a1a",
  },
  preview: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
  },
  bottom: {
    position: "absolute",
    bottom: 0,
    left: 0,
    right: 0,
  },
  titleOverlay: {
    position: "absolute",
    top: 24,
    left: 24,
    zIndex: 10,
  },
  settingsTile: {
    position: "absolute",
    bottom: 24,
    right: 24,
    zIndex: 10,
  },
});
