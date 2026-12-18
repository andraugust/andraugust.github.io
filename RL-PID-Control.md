---
layout: default
title: "RL PID Control"
published: false
---

# RL PID Control

* TOC
{:toc}

## Control Background

Control systems are dynamical systems driven by external inputs called _controls_. A common control system is defined by two equations:


$$
\begin{align}
    \dot{x}(t) &= f(x(t), u(t)) \\
    y(t) &= h(x(t))
\end{align}
$$


where $$x$$ is the system's state, $$u$$ is the control input, $$y$$ is the process/measurement variable, $$h$$ is a measurement model, and $$f$$ is the dynamics model.

## Control Design

Consider the task of designing a control $$u(t)$$ that drives $$y(t)$$ to a given reference value $$r(t)$$. Using the error $$e(t) = r(t) - y(t)$$, a control that's often effective in practice is the proportional-integral-derivative (PID) control defined by


$$
u(t) = K_P\ e(t) + K_I \int_0^t e(t')\ dt' + K_D \frac{de(t)}{dt}
$$


PID controllers have three tuneable parameters $$K_P, K_I$$, and $$K_D$$. Tuning these parameters is easy when the system is linear or the dynamics model is known, but nonlinear systems with unknown dynamics are more difficult - a set of gains that work around one operating point may not generalize well to others.

This paper proposes a reinforcement learning approach to finding PID coefficients for nonlinear systems.

## RL Background

RL is a class of algorithms used for finding controls when system dynamics and action-based rewards are initially unknown but can be learned through interaction with an environment.

The basic framework consists of an agent (controller) that measures an environment state $$s$$, then chooses an action $$a$$, receives a reward $$r$$, and finally ends up in a new state $$s'$$. The agent continues acting and receiving rewards while updating its control function in order to maximize cumulative reward over time. 

An example RL algorithm is Q-learning. In Q-learning, every state and action is assigned a number $$Q(s,a)$$ representing the reward the agent expects to receive if it takes action $$a$$ from a given state $$s$$ and follows the optimal policy thereafter. If this function were known, the optimal action in each state is just the $$a$$ that maximizes $$Q$$: $$a^* = \arg \max_a  Q(s,a)$$. 



## Benchmarks

Other
