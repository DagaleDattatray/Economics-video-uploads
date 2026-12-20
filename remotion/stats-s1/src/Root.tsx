import React from 'react';
import {Composition, Still} from 'remotion';
import {Ep1, EP1_FRAMES} from './ep1/Ep1';
import {Thumb} from './ep1/Thumb';
export const RemotionRoot: React.FC = () => (<>
  <Composition id="Ep1" component={Ep1} durationInFrames={EP1_FRAMES} fps={30} width={1920} height={1080} />
  <Still id="Thumb" component={Thumb} width={1280} height={720} />
</>);
