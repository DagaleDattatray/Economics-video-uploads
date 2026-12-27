import React from 'react';
import {Composition, Still} from 'remotion';
import {Ep3, EP3_FRAMES} from './ep3/Ep3';
import {Thumb3} from './ep3/Thumb';
export const RemotionRoot: React.FC = () => (<>
  <Composition id="Ep3" component={Ep3} durationInFrames={EP3_FRAMES} fps={30} width={1920} height={1080} />
  <Still id="Thumb3" component={Thumb3} width={1280} height={720} />
</>);
