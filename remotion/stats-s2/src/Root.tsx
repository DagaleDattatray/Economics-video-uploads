import React from 'react';
import {Composition, Still} from 'remotion';
import {Ep2, EP2_FRAMES} from './ep2/Ep2';
import {Thumb2} from './ep2/Thumb';
export const RemotionRoot: React.FC = () => (<>
  <Composition id="Ep2" component={Ep2} durationInFrames={EP2_FRAMES} fps={30} width={1920} height={1080} />
  <Still id="Thumb2" component={Thumb2} width={1280} height={720} />
</>);
