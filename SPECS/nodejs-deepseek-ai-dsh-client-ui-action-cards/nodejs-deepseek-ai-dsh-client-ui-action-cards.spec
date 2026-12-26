# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-action-cards
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Action cards below completed answers: the shared card frame, kind bodies and the layer that hides the answer blocks offering them
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7f869ef43ce1089ccc00803735b5d3e4218556c9f46a5e4d4cd24361abf15733
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-action-cards/-/dsh-client-ui-action-cards-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Action cards below completed answers: the shared card frame, kind bodies and the layer that hides the answer blocks offering them

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-action-cards/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-action-cards/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-action-cards

%changelog
%autochangelog
