# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-terminal
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Persistent PTY session seam for the DeepSeek Harness — owner-scoped ids, backend registry, interactive sends, reads, signals, and awaited cleanup
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:403b4685b867a14cc7ac3d36caafdf7b8ecba22fb1ea84183d6865727bd66d90
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-terminal/-/dsh-terminal-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Persistent PTY session seam for the DeepSeek Harness — owner-scoped ids, backend registry, interactive sends, reads, signals, and awaited cleanup

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-terminal/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-terminal/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-terminal

%changelog
%autochangelog
