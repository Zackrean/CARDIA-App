import React from 'react';
import { Pressable, Text, View } from 'react-native';
import { useRouter } from 'expo-router';
import { Screen, Btn, Pill } from '../components/ui';
import { Beat } from '../components/Beat';
import { BeatStrip } from '../components/BeatStrip';
import { C, LABEL, useScale } from '../constants/theme';
import { useApp } from '../state/AppContext';

export default function Results() {
  const s = useScale();
  const router = useRouter();
  const { result, request } = useApp();
  if (!result || !request) {
    return <Screen bg={C.gray}><Text style={{ fontSize: s(18), fontWeight: '700' }}>No sequence yet. Open Detect first.</Text></Screen>;
  }
  const total = result.detections.length;
  const typed = !!request.beats;
  const shown = result.detections.slice(0, 60);
  const nonZero = Object.entries(result.counts).filter(([, n]) => n > 0);

  return (
    <Screen bg={C.gray}>
      <Pressable onPress={() => router.back()} accessibilityRole="button"><Text style={{ fontWeight: '700', fontSize: s(16) }}>←  Back</Text></Pressable>
      <View style={{ flexDirection: 'row', alignItems: 'flex-start', gap: s(6), marginTop: s(14) }}>
        <Text style={{ fontSize: s(150), lineHeight: s(150), fontWeight: '800', letterSpacing: -s(4) }}>{total}</Text>
        <Beat s="V" size={s(46)} />
      </View>
      <Text style={{ fontSize: s(20), fontWeight: '800' }}>
        detections in {result.beatCount} beats{request.record ? ` (record ${request.record})` : ''}
      </Text>

      {typed && <View style={{ marginTop: s(16) }}><BeatStrip seq={request.beats!} size={s(22)} gap={3} wrap /></View>}

      <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: s(8), marginTop: s(16) }}>
        {nonZero.length ? nonZero.map(([p, n]) => <Pill key={p} text={`${n} ${LABEL[p].toLowerCase()}`} />) : <Pill text="No pattern found" />}
      </View>
      {total === 0 && (
        <Text style={{ marginTop: s(14), color: C.mid, fontSize: s(15) }}>
          Every machine stayed in or returned to its start state. This is the expected result for a normal rhythm.
        </Text>
      )}

      <View style={{ marginTop: s(18), gap: s(8) }}>
        {shown.map((d, i) => (
          <View key={i} style={{ flexDirection: 'row', alignItems: 'center', gap: s(14), backgroundColor: C.white,
            borderRadius: s(24), paddingVertical: s(10), paddingHorizontal: s(16), minHeight: s(56) }}>
            <Beat s="V" size={s(30)} />
            <View style={{ flex: 1 }}>
              <Text style={{ fontWeight: '800', fontSize: s(16) }}>{LABEL[d.pattern]}{d.length ? ` (${d.length})` : ''}</Text>
              <Text style={{ color: C.mid, fontSize: s(14) }}>
                {d.beatNumber === d.endBeat ? `beat ${d.beatNumber}` : `beats ${d.beatNumber} to ${d.endBeat}`}
                {d.time != null ? ` · ${d.time}s` : ''}
              </Text>
            </View>
          </View>
        ))}
        {total > shown.length && <Text style={{ color: C.mid }}>Showing the first {shown.length} of {total}.</Text>}
      </View>

      <Btn label="Step through" onPress={() => router.push('/step')} style={{ marginTop: s(20) }} />
      <Text style={{ color: C.mid, fontSize: s(13), marginTop: s(12) }}>Educational use only. Not a diagnostic tool.</Text>
    </Screen>
  );
}
