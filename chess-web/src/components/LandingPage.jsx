import React from 'react';

export default function LandingPage({ onStart }) {
    return (
        <div className="landing-page">
            <div className="landing-overlay"></div>
            
            <div className="landing-content">
                <h1 className="landing-title">SMART CHESS</h1>
                <p className="landing-subtitle">Play against a powerful AI engine</p>
                
                <button className="start-button" onClick={onStart}>
                    START GAME
                </button>
            </div>
        </div>
    );
}
