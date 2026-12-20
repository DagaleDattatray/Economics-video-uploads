import React from 'react';
import {Composition} from 'remotion';
import {Medicine} from './Medicine';
export const RemotionRoot: React.FC = () => (
  <Composition id="Medicine" component={Medicine} durationInFrames={438} fps={30} width={1920} height={1080} />
);
