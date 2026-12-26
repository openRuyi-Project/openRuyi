# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-deque
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Zero-dependency circular deque with amortized constant-time end operations and bounded vacant storage
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:1c0f296887b9db31ac6b52c4618c75756173add033bd26693972d840d430db4d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-deque/-/dsh-deque-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-deque) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Zero-dependency circular deque with amortized constant-time end operations and bounded vacant storage

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deque/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deque/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deque

%changelog
%autochangelog
