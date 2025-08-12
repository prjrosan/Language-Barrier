import React, { useState, useRef, useEffect } from 'react';

// Simple icons (using Unicode since we don't have lucide-react installed yet)
const MicIcon = () => <span className="text-2xl">🎤</span>;
const TranslateIcon = () => <span className="text-2xl">🌐</span>;
const BookIcon = () => <span className="text-2xl">📚</span>;
const HistoryIcon = () => <span className="text-2xl">📝</span>;
const JLPTIcon = () => <span className="text-2xl">🎓</span>;

const App = () => {
  const [isListening, setIsListening] = useState(false);
  const [currentTranslation, setCurrentTranslation] = useState(null);
  const [translationHistory, setTranslationHistory] = useState([]);
  const [activeTab, setActiveTab] = useState('translate');
  const [isLoading, setIsLoading] = useState(false);
  const [jlptLevel, setJlptLevel] = useState('N5');
  const [currentQuiz, setCurrentQuiz] = useState(null);
  const [quizResults, setQuizResults] = useState(null);

  // Sample phrase bank
  const phraseBank = [
    {
      category: "Shopping",
      phrases: [
        { jp: "これはいくらですか？", en: "How much is this?", tip: "Always use polite form (-desu)" },
        { jp: "袋をお願いします", en: "A bag, please", tip: "Many stores charge for bags" },
        { jp: "カードで払えますか？", en: "Can I pay by card?", tip: "Not all shops accept cards" }
      ]
    },
    {
      category: "Restaurant",
      phrases: [
        { jp: "お水をください", en: "Water, please", tip: "Water is usually free" },
        { jp: "お会計をお願いします", en: "The bill, please", tip: "Pay at counter, not table" },
        { jp: "アレルギーがあります", en: "I have allergies", tip: "Mention before ordering" }
      ]
    },
    {
      category: "General",
      phrases: [
        { jp: "すみません", en: "Excuse me/Sorry", tip: "Used for both apology and attention" },
        { jp: "ありがとうございます", en: "Thank you very much", tip: "Always use polite form" },
        { jp: "わかりません", en: "I don't understand", tip: "Don't be afraid to say this" }
      ]
    }
  ];

  // Simulate translation process
  const simulateTranslation = (text) => {
    setIsLoading(true);
    
    // Simulate API call delay
    setTimeout(() => {
      const mockResult = {
        id: Date.now(),
        original: text || "これはいくらですか？",
        translated: "How much is this?",
        confidence: 0.95,
        context: "shopping",
        culturalTip: "Always use polite form (-desu) when talking to shop staff in Japan.",
        timestamp: new Date().toLocaleTimeString()
      };
      
      setCurrentTranslation(mockResult);
      setTranslationHistory(prev => [mockResult, ...prev]);
      setIsLoading(false);
    }, 1500);
  };

  const toggleListening = () => {
    if (!isListening) {
      setIsListening(true);
      // Simulate listening for 3 seconds then translate
      setTimeout(() => {
        setIsListening(false);
        simulateTranslation();
      }, 3000);
    } else {
      setIsListening(false);
    }
  };

  const TabButton = ({ id, icon, label, active, onClick }) => (
    <button
      onClick={onClick}
      className={`flex flex-col items-center px-4 py-3 rounded-lg transition-all duration-200 ${
        active 
          ? 'bg-white/20 text-white shadow-lg' 
          : 'text-white/70 hover:bg-white/10 hover:text-white'
      }`}
    >
      {icon}
      <span className="text-sm mt-1 font-medium">{label}</span>
    </button>
  );

  const TranslateTab = () => (
    <div className="space-y-6">
      {/* Current Translation Display */}
      {currentTranslation && (
        <div className="glass-effect rounded-2xl p-6 slide-up">
          <div className="space-y-4">
            <div className="border-b border-gray-200 pb-4">
              <p className="text-gray-600 text-sm font-medium mb-2">Original (Japanese)</p>
              <p className="text-lg font-medium text-gray-800">{currentTranslation.original}</p>
            </div>
            
            <div className="border-b border-gray-200 pb-4">
              <p className="text-gray-600 text-sm font-medium mb-2">Translation (English)</p>
              <p className="text-xl font-semibold text-blue-600">{currentTranslation.translated}</p>
            </div>
            
            {currentTranslation.culturalTip && (
              <div className="bg-amber-50 border border-amber-200 rounded-lg p-4">
                <p className="text-amber-800 text-sm">
                  <span className="font-semibold">💡 Cultural Tip:</span> {currentTranslation.culturalTip}
                </p>
              </div>
            )}
            
            <div className="flex justify-between text-sm text-gray-500">
              <span>Context: {currentTranslation.context}</span>
              <span>Confidence: {Math.round(currentTranslation.confidence * 100)}%</span>
              <span>{currentTranslation.timestamp}</span>
            </div>
          </div>
        </div>
      )}

      {/* Main Translation Button */}
      <div className="glass-effect rounded-2xl p-8 text-center">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Real-time Translation</h2>
        
        {isLoading ? (
          <div className="space-y-4">
            <div className="w-20 h-20 mx-auto bg-blue-100 rounded-full flex items-center justify-center pulse-animation">
              <TranslateIcon />
            </div>
            <p className="text-gray-600">Processing translation...</p>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-blue-500 h-2 rounded-full animate-pulse" style={{width: '70%'}}></div>
            </div>
          </div>
        ) : (
          <div className="space-y-4">
            <button
              onClick={toggleListening}
              className={`w-24 h-24 rounded-full flex items-center justify-center transition-all duration-200 transform hover:scale-105 ${
                isListening 
                  ? 'bg-red-500 text-white pulse-animation shadow-2xl' 
                  : 'bg-blue-500 text-white hover:bg-blue-600 shadow-lg'
              }`}
            >
              <MicIcon />
            </button>
            
            <div>
              <p className="text-lg font-semibold text-gray-800 mb-2">
                {isListening ? 'Listening...' : 'Tap to Start'}
              </p>
              <p className="text-gray-600">
                {isListening 
                  ? 'Speak in Japanese, I\'m listening!' 
                  : 'Hold and speak Japanese for real-time translation'
                }
              </p>
            </div>
          </div>
        )}
      </div>

      {/* Quick Test Button */}
      <div className="text-center">
        <button
          onClick={() => simulateTranslation()}
          className="bg-white/20 text-white px-6 py-3 rounded-lg hover:bg-white/30 transition-all duration-200"
        >
          Demo Translation
        </button>
      </div>
    </div>
  );

  const PhraseBankTab = () => (
    <div className="space-y-6">
      <div className="glass-effect rounded-2xl p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center gap-3">
          <BookIcon />
          Essential Phrases
        </h2>
        
        <div className="space-y-6">
          {phraseBank.map((category, categoryIndex) => (
            <div key={categoryIndex} className="border-b border-gray-200 last:border-b-0 pb-6 last:pb-0">
              <h3 className="text-lg font-semibold text-gray-700 mb-4">{category.category}</h3>
              <div className="space-y-3">
                {category.phrases.map((phrase, phraseIndex) => (
                  <div key={phraseIndex} className="bg-gray-50 rounded-lg p-4 hover:bg-gray-100 transition-colors">
                    <div className="space-y-2">
                      <p className="font-medium text-gray-800">{phrase.jp}</p>
                      <p className="text-blue-600 font-medium">{phrase.en}</p>
                      <p className="text-sm text-gray-500 italic">💡 {phrase.tip}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  const HistoryTab = () => (
    <div className="space-y-6">
      <div className="glass-effect rounded-2xl p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center gap-3">
          <HistoryIcon />
          Translation History
        </h2>
        
        {translationHistory.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg">No translations yet</p>
            <p className="text-gray-400">Start translating to see your history here</p>
          </div>
        ) : (
          <div className="space-y-4">
            {translationHistory.map((item) => (
              <div key={item.id} className="bg-gray-50 rounded-lg p-4 hover:bg-gray-100 transition-colors">
                <div className="space-y-2">
                  <div className="flex justify-between items-start">
                    <p className="font-medium text-gray-800">{item.original}</p>
                    <span className="text-xs text-gray-500">{item.timestamp}</span>
                  </div>
                  <p className="text-blue-600">{item.translated}</p>
                  {item.culturalTip && (
                    <p className="text-sm text-gray-600 italic">💡 {item.culturalTip}</p>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );

  const JLPTPracticeTab = () => {
    const [practiceType, setPracticeType] = useState('grammar');
    const [selectedLevel, setSelectedLevel] = useState('N5');

    const generateMockQuiz = (type, level) => {
      const mockQuizzes = {
        grammar: {
          N5: {
            questions: [
              {
                id: 1,
                question: "私は学生___。",
                options: ["です", "である", "だ", "なのです"],
                correct: 0,
                explanation: "です is the polite form of the copula"
              },
              {
                id: 2,
                question: "今、勉強___います。",
                options: ["して", "され", "し", "する"],
                correct: 0,
                explanation: "して + いる forms the continuous aspect"
              }
            ]
          }
        },
        kanji: {
          N5: {
            questions: [
              {
                id: 1,
                question: "What does this kanji mean: 人",
                options: ["person", "water", "fire", "tree"],
                correct: 0,
                explanation: "人 means person or human"
              },
              {
                id: 2,
                question: "What is the reading of: 日",
                options: ["にち", "せい", "こう", "どう"],
                correct: 0,
                explanation: "日 can be read as にち (day)"
              }
            ]
          }
        }
      };

      return mockQuizzes[type]?.[level] || { questions: [] };
    };

    const startQuiz = () => {
      const quiz = generateMockQuiz(practiceType, selectedLevel);
      setCurrentQuiz({
        ...quiz,
        level: selectedLevel,
        type: practiceType,
        currentQuestion: 0,
        userAnswers: [],
        startTime: Date.now()
      });
    };

    const answerQuestion = (answerIndex) => {
      if (!currentQuiz) return;

      const newAnswers = [...currentQuiz.userAnswers, answerIndex];
      const nextQuestion = currentQuiz.currentQuestion + 1;

      if (nextQuestion >= currentQuiz.questions.length) {
        // Quiz completed
        const correctCount = newAnswers.reduce((count, answer, index) => {
          return count + (answer === currentQuiz.questions[index].correct ? 1 : 0);
        }, 0);

        const results = {
          score: correctCount,
          total: currentQuiz.questions.length,
          percentage: Math.round((correctCount / currentQuiz.questions.length) * 100),
          answers: newAnswers,
          questions: currentQuiz.questions,
          timeTaken: Math.round((Date.now() - currentQuiz.startTime) / 1000)
        };

        setQuizResults(results);
        setCurrentQuiz(null);
      } else {
        setCurrentQuiz({
          ...currentQuiz,
          currentQuestion: nextQuestion,
          userAnswers: newAnswers
        });
      }
    };

    const resetQuiz = () => {
      setCurrentQuiz(null);
      setQuizResults(null);
    };

    if (currentQuiz) {
      const currentQ = currentQuiz.questions[currentQuiz.currentQuestion];
      return (
        <div className="space-y-6">
          <div className="glass-effect rounded-2xl p-6">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-800">
                {practiceType.charAt(0).toUpperCase() + practiceType.slice(1)} Quiz - {selectedLevel}
              </h2>
              <span className="text-sm text-gray-600">
                Question {currentQuiz.currentQuestion + 1} of {currentQuiz.questions.length}
              </span>
            </div>

            <div className="mb-6">
              <h3 className="text-lg font-medium text-gray-800 mb-4">{currentQ.question}</h3>
              <div className="space-y-3">
                {currentQ.options.map((option, index) => (
                  <button
                    key={index}
                    onClick={() => answerQuestion(index)}
                    className="w-full text-left p-4 bg-gray-50 hover:bg-blue-50 border border-gray-200 hover:border-blue-300 rounded-lg transition-colors"
                  >
                    <span className="font-medium text-gray-700">{index + 1}. </span>
                    {option}
                  </button>
                ))}
              </div>
            </div>

            <div className="w-full bg-gray-200 rounded-full h-2">
              <div 
                className="bg-blue-500 h-2 rounded-full transition-all duration-300"
                style={{ width: `${((currentQuiz.currentQuestion + 1) / currentQuiz.questions.length) * 100}%` }}
              ></div>
            </div>
          </div>
        </div>
      );
    }

    if (quizResults) {
      return (
        <div className="space-y-6">
          <div className="glass-effect rounded-2xl p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">Quiz Results</h2>
            
            <div className="text-center mb-6">
              <div className="text-4xl font-bold text-blue-600 mb-2">
                {quizResults.percentage}%
              </div>
              <div className="text-lg text-gray-600">
                {quizResults.score} out of {quizResults.total} correct
              </div>
              <div className="text-sm text-gray-500 mt-2">
                Completed in {quizResults.timeTaken} seconds
              </div>
            </div>

            <div className="space-y-4 mb-6">
              {quizResults.questions.map((question, index) => {
                const userAnswer = quizResults.answers[index];
                const isCorrect = userAnswer === question.correct;
                
                return (
                  <div key={index} className={`p-4 rounded-lg border-2 ${isCorrect ? 'border-green-200 bg-green-50' : 'border-red-200 bg-red-50'}`}>
                    <div className="font-medium mb-2">{question.question}</div>
                    <div className="text-sm text-gray-600 mb-2">
                      Your answer: {question.options[userAnswer]} {isCorrect ? '✅' : '❌'}
                    </div>
                    {!isCorrect && (
                      <div className="text-sm text-gray-600 mb-2">
                        Correct answer: {question.options[question.correct]}
                      </div>
                    )}
                    <div className="text-sm text-gray-500">{question.explanation}</div>
                  </div>
                );
              })}
            </div>

            <div className="flex gap-4 justify-center">
              <button
                onClick={startQuiz}
                className="bg-blue-500 text-white px-6 py-3 rounded-lg hover:bg-blue-600 transition-colors"
              >
                Try Again
              </button>
              <button
                onClick={resetQuiz}
                className="bg-gray-500 text-white px-6 py-3 rounded-lg hover:bg-gray-600 transition-colors"
              >
                Back to Menu
              </button>
            </div>
          </div>
        </div>
      );
    }

    return (
      <div className="space-y-6">
        <div className="glass-effect rounded-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center gap-3">
            <JLPTIcon />
            JLPT Practice
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            {/* Level Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-3">JLPT Level</label>
              <div className="grid grid-cols-5 gap-2">
                {['N5', 'N4', 'N3', 'N2', 'N1'].map((level) => (
                  <button
                    key={level}
                    onClick={() => setSelectedLevel(level)}
                    className={`p-3 rounded-lg border-2 transition-colors font-medium ${
                      selectedLevel === level
                        ? 'border-blue-500 bg-blue-50 text-blue-700'
                        : 'border-gray-200 bg-white text-gray-700 hover:border-gray-300'
                    }`}
                  >
                    {level}
                  </button>
                ))}
              </div>
            </div>

            {/* Practice Type */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-3">Practice Type</label>
              <div className="space-y-2">
                {[
                  { id: 'grammar', label: '📝 Grammar', desc: 'Sentence patterns and structures' },
                  { id: 'kanji', label: '🔤 Kanji', desc: 'Character reading and meaning' },
                  { id: 'vocabulary', label: '📚 Vocabulary', desc: 'Word meanings and usage' },
                  { id: 'listening', label: '🎧 Listening', desc: 'Audio comprehension (Coming Soon)' }
                ].map((type) => (
                  <button
                    key={type.id}
                    onClick={() => setPracticeType(type.id)}
                    disabled={type.id === 'listening' || type.id === 'vocabulary'}
                    className={`w-full text-left p-3 rounded-lg border-2 transition-colors ${
                      practiceType === type.id
                        ? 'border-blue-500 bg-blue-50'
                        : 'border-gray-200 bg-white hover:border-gray-300'
                    } ${(type.id === 'listening' || type.id === 'vocabulary') ? 'opacity-50 cursor-not-allowed' : ''}`}
                  >
                    <div className="font-medium text-gray-800">{type.label}</div>
                    <div className="text-sm text-gray-600">{type.desc}</div>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Level Info */}
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
            <h3 className="font-semibold text-blue-800 mb-2">{selectedLevel} Level Overview</h3>
            <div className="text-sm text-blue-700">
              {selectedLevel === 'N5' && 'Basic level: Hiragana, katakana, basic kanji, simple grammar patterns'}
              {selectedLevel === 'N4' && 'Elementary level: More kanji, te-form, basic keigo, everyday conversations'}
              {selectedLevel === 'N3' && 'Intermediate level: Complex grammar, newspapers, business situations'}
              {selectedLevel === 'N2' && 'Upper-intermediate: Advanced grammar, abstract concepts, formal writing'}
              {selectedLevel === 'N1' && 'Advanced level: Native-level reading, complex grammar, specialized vocabulary'}
            </div>
          </div>

          {/* Start Button */}
          <div className="text-center">
            <button
              onClick={startQuiz}
              disabled={practiceType === 'listening' || practiceType === 'vocabulary'}
              className="bg-blue-500 text-white px-8 py-4 rounded-lg hover:bg-blue-600 transition-colors font-medium text-lg disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Start {practiceType.charAt(0).toUpperCase() + practiceType.slice(1)} Practice
            </button>
            <p className="text-sm text-gray-600 mt-2">
              Practice with realistic JLPT-style questions
            </p>
          </div>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="glass-effect rounded-lg p-4 text-center">
            <div className="text-2xl font-bold text-green-600">85%</div>
            <div className="text-sm text-gray-600">Average Score</div>
          </div>
          <div className="glass-effect rounded-lg p-4 text-center">
            <div className="text-2xl font-bold text-blue-600">24</div>
            <div className="text-sm text-gray-600">Quizzes Completed</div>
          </div>
          <div className="glass-effect rounded-lg p-4 text-center">
            <div className="text-2xl font-bold text-purple-600">7</div>
            <div className="text-sm text-gray-600">Day Streak</div>
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="min-h-screen p-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">Language Barrier</h1>
          <p className="text-white/80 text-lg">Real-time Japanese Translation for Students</p>
        </div>

        {/* Navigation */}
        <div className="flex justify-center mb-8">
          <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-2 flex gap-2">
            <TabButton
              id="translate"
              icon={<TranslateIcon />}
              label="Translate"
              active={activeTab === 'translate'}
              onClick={() => setActiveTab('translate')}
            />
            <TabButton
              id="jlpt"
              icon={<JLPTIcon />}
              label="JLPT Practice"
              active={activeTab === 'jlpt'}
              onClick={() => setActiveTab('jlpt')}
            />
            <TabButton
              id="phrases"
              icon={<BookIcon />}
              label="Phrases"
              active={activeTab === 'phrases'}
              onClick={() => setActiveTab('phrases')}
            />
            <TabButton
              id="history"
              icon={<HistoryIcon />}
              label="History"
              active={activeTab === 'history'}
              onClick={() => setActiveTab('history')}
            />
          </div>
        </div>

        {/* Content */}
        <div className="mb-8">
          {activeTab === 'translate' && <TranslateTab />}
          {activeTab === 'jlpt' && <JLPTPracticeTab />}
          {activeTab === 'phrases' && <PhraseBankTab />}
          {activeTab === 'history' && <HistoryTab />}
        </div>

        {/* Footer */}
        <div className="text-center text-white/60 text-sm">
          <p>Designed for foreign students in Japan 🇯🇵</p>
          <p className="mt-1">Target response time: ≤2 seconds</p>
          <p className="mt-2 text-white/80 font-medium">Created by <strong>Praja Rosan</strong></p>
        </div>
      </div>
    </div>
  );
};

export default App; 