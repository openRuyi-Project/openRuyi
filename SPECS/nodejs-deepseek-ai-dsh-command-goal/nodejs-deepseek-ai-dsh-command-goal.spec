# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-command-goal
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Human-facing slash command for persisted same-session goals
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7e081f1df82c5b65d7523fa8f155389effc94f8ab5650f02240cb7d15df85a2a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-command-goal/-/dsh-command-goal-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Human-facing slash command for persisted same-session goals

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-goal/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-goal/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-goal

%changelog
%autochangelog
