import React from 'react';
import {MDXProvider} from '@mdx-js/react';
import Chatbot from '../components/Chatbot/Chatbot';
import DifficultySelector from '../components/Personalization/DifficultySelector';
import LanguageSelector from '../components/Personalization/LanguageSelector';

// Custom components to be used in MDX
const MDXComponents = {
  Chatbot,
  DifficultySelector,
  LanguageSelector,
};

export default function MDXComponentsWrapper({children}) {
  return <MDXProvider components={MDXComponents}>{children}</MDXProvider>;
}