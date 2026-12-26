# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-llm-deepseek
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        DeepSeek Messages adapter
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:48cfb90bd27d7da8316172c05a4021275bbdc7b7422ff3073add8e80703d0216
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-llm-deepseek/-/dsh-llm-deepseek-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-llm-deepseek) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(eventsource-parser) = 3.1.1
BuildRequires:  npm(semver) = 7.8.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-anonymous-user-id) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(eventsource-parser) = 3.1.1
Requires:       npm(semver) = 7.8.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-anonymous-user-id) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5

%description
DeepSeek Messages adapter

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek

%changelog
%autochangelog
